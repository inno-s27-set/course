// Prettier owns general formatting (tables, lists, emphasis, code
// fences, JSON/YAML) for organisation docs and configs; @eslint/markdown
// linting cannot do this. ESLint owns prose line breaks: the
// sentences-per-line rules split multi-sentence lines and join wrapped
// sentences, so proseWrap must stay "preserve". "never" would join
// one-sentence-per-line paragraphs back into multi-sentence lines and
// "always" would rewrap long sentences across lines; both fight the
// ESLint rules. The treefmt pipeline (ESLint --fix, then Prettier,
// then ESLint check) applies both in that order.
export default {
  proseWrap: "preserve",
};
