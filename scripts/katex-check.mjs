// Reads a JSON array of {file, line, expr, display} from stdin and tries to compile
// each formula with KaTeX, using the shared macros in katex-macros.json.
// Writes a JSON array of errors {file, line, message} to stdout.
import { readFileSync } from "node:fs";
import katex from "katex";

const macros = JSON.parse(
  readFileSync(new URL("../katex-macros.json", import.meta.url), "utf8"),
);
const items = JSON.parse(readFileSync(0, "utf8"));
const errors = [];

for (const { file, line, expr, display } of items) {
  try {
    katex.renderToString(expr, {
      displayMode: display,
      throwOnError: true,
      strict: "error",
      macros: { ...macros },
    });
  } catch (err) {
    errors.push({ file, line, message: `KaTeX: ${err.message} — in: ${expr}` });
  }
}

process.stdout.write(JSON.stringify(errors));
