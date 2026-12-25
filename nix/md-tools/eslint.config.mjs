import markdown from "@eslint/markdown";
import sentencesPerLine from "eslint-plugin-sentences-per-line";

// Shared organisation Markdown linting (see ../../flake.nix). Consumer
// ignores (backlog/, fixtures/, …) are prepended by each repo's own
// eslint.config.mjs or by the generated config the treefmt wrapper
// uses; this file intentionally carries no per-repo paths.
export default [
  ...markdown.configs.recommended,
  {
    // These docs render on GitHub (GFM), not CommonMark. Without this,
    // tables parse as paragraphs and `no-split-sentence` reports every
    // table row with no possible fix.
    // `frontmatter: "yaml"` (opt-in, off by default in @eslint/markdown)
    // parses a leading --- block as a yaml node instead of prose, so the
    // sentences-per-line rules, which only visit paragraph nodes, leave
    // frontmatter untouched instead of joining its lines. Files without
    // frontmatter parse exactly as before.
    files: ["**/*.md"],
    language: "markdown/gfm",
    languageOptions: {
      frontmatter: "yaml",
    },
  },
  {
    ...sentencesPerLine.configs.recommended,
    files: ["**/*.md"],
    rules: {
      // Merge, don't replace: this object would otherwise drop the
      // recommended `one` rule (split multi-sentence lines).
      ...sentencesPerLine.configs.recommended.rules,
      // Join wrapped prose sentences back onto one line; complements
      // the recommended `one` rule, which splits multi-sentence lines.
      "sentences-per-line/no-split-sentence": "error",
    },
  },
];
