#!/usr/bin/env python3
"""Aggiorna l'indice vettoriale per l'API RAG (Amazon S3 Vectors + Amazon Bedrock).

- Divide ogni pagina in chunk (uno per sezione H2) con chiave stabile `<id>#<sezione>`.
- Calcola un hash del testo (+ modello): ricalcola l'embedding solo dei chunk cambiati.
- Cancella dall'indice i chunk che non esistono più.
- Ogni vettore porta in metadata `status`, così l'API può filtrare `?status=reviewed`.

Lo stato precedente si legge dall'indice stesso (metadata `hash`), quindi non serve
un manifest separato. Cambiare EMBED_MODEL_ID o EMBED_DIM ricalcola tutto
(e richiede un nuovo indice se cambia la dimensione).

Variabili d'ambiente:
  VECTOR_BUCKET   nome del vector bucket S3 Vectors
  VECTOR_INDEX    nome dell'indice (creato con nonFilterableMetadataKeys=["text"])
  AWS_REGION      regione di S3 Vectors (es. eu-north-1)
  BEDROCK_REGION  regione Bedrock dove il modello è disponibile (default: AWS_REGION)
  EMBED_MODEL_ID  default amazon.titan-embed-text-v2:0
  EMBED_DIM       default 1024
  SITE_URL        default https://naturae.wiki

Uso locale senza AWS:  python scripts/embed.py --dry-run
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

MODEL = os.environ.get("EMBED_MODEL_ID", "amazon.titan-embed-text-v2:0")
DIM = int(os.environ.get("EMBED_DIM", "1024"))
SITE_URL = os.environ.get("SITE_URL", "https://naturae.wiki").rstrip("/")
MAX_CHARS = 20_000  # margine sotto il limite di token del modello
BATCH = 100


def build_chunks() -> dict[str, dict]:
    out: dict[str, dict] = {}
    for page in load_pages():
        if page.error or not page.meta:
            print(f"salto {page.path}: {page.error}", file=sys.stderr)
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
    ap.add_argument("--dry-run", action="store_true", help="mostra i chunk senza contattare AWS")
    args = ap.parse_args()

    chunks = build_chunks()
    if args.dry_run:
        for key, c in chunks.items():
            print(f"{key:70} {c['metadata']['status']:10} {len(c['text']):6} car.")
        print(f"\n{len(chunks)} chunk")
        return 0

    import boto3

    bucket, index = os.environ["VECTOR_BUCKET"], os.environ["VECTOR_INDEX"]
    region = os.environ.get("AWS_REGION")
    s3v = boto3.client("s3vectors", region_name=region)
    bedrock = boto3.client("bedrock-runtime", region_name=os.environ.get("BEDROCK_REGION", region))

    old = existing_hashes(s3v, bucket, index)
    changed = [k for k, c in chunks.items() if old.get(k) != c["metadata"]["hash"]]
    removed = [k for k in old if k not in chunks]
    print(f"{len(chunks)} chunk totali, {len(changed)} da (ri)calcolare, {len(removed)} da cancellare")

    for i in range(0, len(changed), BATCH):
        batch = changed[i : i + BATCH]
        vectors = [
            {"key": k, "data": {"float32": embed(bedrock, chunks[k]["text"])}, "metadata": chunks[k]["metadata"]}
            for k in batch
        ]
        s3v.put_vectors(vectorBucketName=bucket, indexName=index, vectors=vectors)
        print(f"  caricati {i + len(batch)}/{len(changed)}")

    for i in range(0, len(removed), 500):
        s3v.delete_vectors(vectorBucketName=bucket, indexName=index, keys=removed[i : i + 500])
    if removed:
        print(f"  cancellati {len(removed)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
