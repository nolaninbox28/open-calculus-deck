# Changelog

## 0.3.0 — 2026-12-31

- New deck: Calculus I::Applications of Derivatives (30 cards) — critical
  points, Fermat/Extreme Value/Rolle/Mean Value theorems, first and second
  derivative tests, concavity and inflection points, L'Hospital's rule,
  motion, linearization and differentials, related rates, optimization, and
  curve sketching. Markdown source plus generated TSV
  (`decks/calculus-1/04-applications.md` / `.tsv`).
- Combined `decks/calculus-1/calculus-1.tsv` refreshed to the full
  120-card set, so one import gets every subdeck. Total deck: 120 cards.

## 0.2.0 — 2026-12-29

- New deck: Calculus I::Derivatives (30 cards) — limit definition,
  power/product/quotient/chain rules, trig/exponential/log derivatives,
  differentiability vs. continuity, tangent lines, implicit and
  logarithmic differentiation. Markdown source plus generated TSV
  (`decks/calculus-1/03-derivatives.md` / `.tsv`).
- Combined `decks/calculus-1/calculus-1.tsv` refreshed to the full
  90-card set (Functions + Limits + Derivatives), so one import gets
  every subdeck. Total deck: 90 cards.

## 0.1.0 — 2026-12-22

- `ocdeck` CLI: `convert`, `validate`, and `stats` for Markdown flashcard
  sources, producing Anki-importable TSV with deck hierarchy, tags, and
  LaTeX preserved (converted to Anki MathJax delimiters).
- Validation for empty fronts/backs, missing answers, duplicate questions,
  and unclosed math delimiters, with `file:line` errors.
- Seed decks: Calculus I::Functions (30 cards) and Calculus I::Limits
  (30 cards), Markdown sources plus generated TSV.
