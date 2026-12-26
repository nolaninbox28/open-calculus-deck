# Changelog

## Unreleased

- New deck: Calculus I::Derivatives (30 cards) — limit definition,
  power/product/quotient/chain rules, trig/exponential/log derivatives,
  differentiability vs. continuity, tangent lines, implicit and
  logarithmic differentiation. Markdown source plus generated TSV
  (`decks/calculus-1/03-derivatives.md` / `.tsv`). Total deck: 90 cards.
  The combined `calculus-1.tsv` is refreshed at the next release.

## 0.1.0 — 2026-12-22

- `ocdeck` CLI: `convert`, `validate`, and `stats` for Markdown flashcard
  sources, producing Anki-importable TSV with deck hierarchy, tags, and
  LaTeX preserved (converted to Anki MathJax delimiters).
- Validation for empty fronts/backs, missing answers, duplicate questions,
  and unclosed math delimiters, with `file:line` errors.
- Seed decks: Calculus I::Functions (30 cards) and Calculus I::Limits
  (30 cards), Markdown sources plus generated TSV.
