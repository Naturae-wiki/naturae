#!/usr/bin/env python3
"""Update the vector index behind the RAG API (Amazon S3 Vectors + Amazon Bedrock).

- Splits each page into chunks (one per H2 section) with a stable key `<id>#<section>`.
- Hashes each chunk's text (+ model): only changed chunks are re-embedded.
- Deletes chunks that no longer exist from the index.
- Every vector carries `status` in its metadata, so the API can filter `?status=reviewed`.

The previous state is read from the index itself (the `hash` metadata), so no separate
manifest is needed. Changing EMBED_MODEL_ID or EMBED_DIM re-embeds everything
(and needs a new index if the dimension changes).

Environment variables:
  VECTOR_BUCKET   S3 Vectors vector bucket name
  VECTOR_INDEX    index name (created with nonFilterableMetadataKeys=["text"])
  AWS_REGION      S3 Vectors region (e.g. eu-north-1)
  BEDROCK_REGION  Bedrock region where the model is available (default: AWS_REGION)
  EMBED_MODEL_ID  default amazon.titan-embed-text-v2:0
  EMBED_DIM       default 1024
  SITE_URL        default https://naturae.wiki

Local use without AWS:  python scripts/embed.py --dry-run
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from content_lib import chunk_page, load_pages  # noqa: E402

MODEL = os.environ.get("EMBED_MODEL_ID") or "amazon.titan-embed-text-v2:0"
DIM = int(os.environ.get("EMBED_DIM") or "1024")
SITE_URL = (os.environ.get("SITE_URL") or "https://naturae.wiki").rstrip("/")
MAX_CHARS = 20_000  # safely under the model's token limit
BATCH = 100


def build_chunks() -> dict[str, dict]:
    out: dict[str, dict] = {}
    for page in load_pages():
        if page.error or not page.meta:
            print(f"skipping {page.path}: {page.error}", file=sys.stderr)
            continue
        for c in chunk_page(page):
            text = c.text[:MAX_CHARS]
            digest = hashlib.sha256(f"{MODEL}|{DIM}|{text}".encode()).hexdigest()[:32]
            out[c.key] = {
                "text": text,
                "metadata": {
                    "page_id": c.page_id,
                    "title": c.meta.get("title", c.page_id),
                    "heading": c.heading,
                    "status": c.meta.get("status", "ai-draft"),
                    "url": f"{SITE_URL}/{c.page_id}",
                    "hash": digest,
                    "text": text,
                },
            }
    return out


def existing_hashes(s3v, bucket: str, index: str) -> dict[str, str]:
    found: dict[str, str] = {}
    token = None
    while True:
        kwargs = {"vectorBucketName": bucket, "indexName": index, "returnMetadata": True, "maxResults": 500}
        if token:
            kwargs["nextToken"] = token
        resp = s3v.list_vectors(**kwargs)
        for v in resp.get("vectors", []):
            found[v["key"]] = (v.get("metadata") or {}).get("hash", "")
        token = resp.get("nextToken")
        if not token:
            return found


def embed(bedrock, text: str) -> list[float]:
    resp = bedrock.invoke_model(
        modelId=MODEL,
        body=json.dumps({"inputText": text, "dimensions": DIM, "normalize": True}),
        contentType="application/json",
        accept="application/json",
    )
    return json.loads(resp["body"].read())["embedding"]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dry-run", action="store_true", help="list chunks without contacting AWS")
    args = ap.parse_args()

    chunks = build_chunks()
    if args.dry_run:
        for key, c in chunks.items():
            print(f"{key:70} {c['metadata']['status']:10} {len(c['text']):6} chars")
        print(f"\n{len(chunks)} chunks")
        return 0

    import boto3

    bucket, index = os.environ["VECTOR_BUCKET"], os.environ["VECTOR_INDEX"]
    region = os.environ.get("AWS_REGION")
    s3v = boto3.client("s3vectors", region_name=region)
    bedrock = boto3.client("bedrock-runtime", region_name=os.environ.get("BEDROCK_REGION") or region)

    old = existing_hashes(s3v, bucket, index)
    changed = [k for k, c in chunks.items() if old.get(k) != c["metadata"]["hash"]]
    removed = [k for k in old if k not in chunks]
    print(f"{len(chunks)} chunks in total, {len(changed)} to (re)embed, {len(removed)} to delete")

    for i in range(0, len(changed), BATCH):
        batch = changed[i : i + BATCH]
        vectors = [
            {"key": k, "data": {"float32": embed(bedrock, chunks[k]["text"])}, "metadata": chunks[k]["metadata"]}
            for k in batch
        ]
        s3v.put_vectors(vectorBucketName=bucket, indexName=index, vectors=vectors)
        print(f"  uploaded {i + len(batch)}/{len(changed)}")

    for i in range(0, len(removed), 500):
        s3v.delete_vectors(vectorBucketName=bucket, indexName=index, keys=removed[i : i + 500])
    if removed:
        print(f"  deleted {len(removed)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
