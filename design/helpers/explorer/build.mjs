import { execFileSync } from "node:child_process";
import { readFileSync, writeFileSync } from "node:fs";
import { parseArgs } from "node:util";
import { build } from "esbuild";
import { compile } from "svelte/compiler";

const { values, positionals } = parseArgs({
  options: { student: { type: "boolean" }, check: { type: "boolean" }, output: { type: "string" } },
  allowPositionals: true,
});
if (positionals.length !== 1)
  throw new Error(
    "Usage: npm run build -- INPUT.json [--student] [--output PAGE.html] [--check]",
  );
const student = values.student;
const output = values.output ?? (student ? "../../../students/views/explorer.html" : "../../views/explorer.html");
const input = readFileSync(positionals[0], "utf8");
// Validate the same bytes we embed, including cross-references and source URLs.
execFileSync(
  student ? "uv" : "python3",
  [
    ...(student ? ["run", "python"] : []),
    "-B",
    "-c",
    student
      ? "import sys; sys.path.insert(0, '..'); from explorer.student import validate; validate(sys.stdin.read())"
      : "import sys, contract; contract.validate(sys.stdin.buffer.read())",
  ],
  { input },
);
const json = JSON.stringify(JSON.parse(input)).replaceAll("<", "\\u003c");

const result = await build({
  entryPoints: [student ? "studentMain.ts" : "main.ts"],
  bundle: true,
  format: "iife",
  minify: true,
  write: false,
  plugins: [
    {
      name: "svelte",
      setup(builder) {
        builder.onLoad({ filter: /\.svelte$/ }, ({ path }) => {
          const { js } = compile(readFileSync(path, "utf8"), {
            filename: path,
            css: "injected",
            discloseVersion: false,
          });
          return { contents: js.code };
        });
      },
    },
  ],
});
if (result.outputFiles.length !== 1) throw new Error("Expected one script");
const html = `<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'">
<title>${student ? "Student" : "Curriculum"} explorer · Software Engineering Tools</title>
</head>
<body>
<main><noscript>Enable JavaScript to explore this offline snapshot.${student ? ' <a href="README.md">Read the Markdown guides</a> in a matching checkout.' : ""}</noscript></main>
<script type="application/json" id="dataset">${json}</script>
<script>${result.outputFiles[0].text}</script>
</body>
</html>
`;
if (values.check) {
  if (readFileSync(output, "utf8") !== html)
    throw new Error(`Stale ${output}. Rebuild the explorer.`);
} else {
  writeFileSync(output, html);
}
