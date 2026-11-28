// Legge da stdin un array JSON di {file, line, expr, display} e prova a compilare
// ogni formula con KaTeX, usando le macro condivise di katex-macros.json.
// Stampa su stdout un array JSON di errori {file, line, message}.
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
