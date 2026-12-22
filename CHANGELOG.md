# Changelog

## 0.1.0 — unreleased

- `ocdeck` CLI: `convert`, `validate`, and `stats` for Markdown flashcard
  sources, producing Anki-importable TSV with deck hierarchy, tags, and
  LaTeX preserved (converted to Anki MathJax delimiters).
- Validation for empty fronts/backs, missing answers, duplicate questions,
  and unclosed math delimiters, with `file:line` errors.
- Seed decks: Calculus I::Functions (30 cards) and Calculus I::Limits
  (30 cards), Markdown sources plus generated TSV.
