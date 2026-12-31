# Open Calculus Deck

**Free, open-source Calculus I flashcards for Anki — written in plain Markdown, with LaTeX that actually renders.**

Most shared calculus decks are locked in binary `.apkg` files: you can't review them, fix a typo, or see what changed. Open Calculus Deck keeps every card in readable Markdown, ships ready-to-import Anki TSV files, and includes a tiny dependency-free converter so you can build decks from your own notes the same way.

## What's inside

- **120 Calculus I cards** (and growing weekly, following a standard Calculus I sequence):
  - `Calculus I::Functions` — 30 cards: domain/range, transformations, composition, inverses, piecewise functions, and the traps that cost exam points.
  - `Calculus I::Limits` — 30 cards: one-sided and infinite limits, factoring/rationalizing, trig limits, squeeze theorem, continuity, IVT, epsilon–delta intuition.
  - `Calculus I::Derivatives` — 30 cards: limit definition, power/product/quotient/chain rules, trig and exponential derivatives, differentiability vs. continuity, tangent lines, implicit and logarithmic differentiation.
  - `Calculus I::Applications of Derivatives` — 30 cards: critical points and extrema tests, Rolle's theorem and the Mean Value Theorem, concavity and inflection points, L'Hospital's rule, motion, linearization, related rates, and optimization.
- Cards focus on **concepts, traps, and worked mini-examples**, not formula memorization alone.
- **Markdown source** for every card in [`decks/`](decks/), so corrections are one-line pull requests.
- **`ocdeck` converter**: Markdown → Anki-importable TSV, preserving LaTeX, tags, and deck hierarchy, with validation for empty cards, duplicates, and unclosed math delimiters.

## Use the decks in Anki (1 minute)

1. Download a TSV from [`decks/calculus-1/`](decks/calculus-1/) — start with `calculus-1.tsv` for the full 120-card set (Functions + Limits + Derivatives + Applications of Derivatives), or grab `01-functions.tsv` / `02-limits.tsv` / `03-derivatives.tsv` / `04-applications.tsv` per topic.
2. In Anki, choose **File → Import** and select the file.
3. Keep the defaults (the file's header tells Anki the separator, deck column, and tags column) and click **Import**.

Cards land in `Calculus I::Functions`, `Calculus I::Limits`, `Calculus I::Derivatives`, and `Calculus I::Applications of Derivatives` subdecks with tags like `domain`, `trap`, and `continuity`, so you can study a topic or drill only the trap cards. Math renders through Anki's built-in MathJax — no add-ons needed.

## Write your own cards

The source format is deliberately boring:

```markdown
# Calculus I

## Functions

### Q: Find the domain of $g(x) = \sqrt{x-2}$.
A: The quantity under a square root must be nonnegative: $x - 2 \ge 0$,
so $x \ge 2$. Domain: $[2, \infty)$.
Tags: function, domain, radical
```

- `#` sets the root deck, `##` a subdeck (`Calculus I::Functions`). An `##` heading containing `::` is used as a full deck path.
- `### Q:` starts a card front, `A:` starts the back, `Tags:` (optional) ends it. Fronts and backs may span multiple lines.
- Inline math `$...$` and display math `$$...$$` are preserved verbatim and converted to Anki's MathJax delimiters `\(...\)` / `\[...\]`. Write `\$` for a literal dollar sign.
- `**bold**` and `` `code` `` are supported; everything else is plain text.

Convert and check your files with the included CLI (Python 3.9+, zero dependencies):

```bash
pip install .            # or run with PYTHONPATH=src python3 -m open_calculus_deck

ocdeck validate decks/calculus-1/01-functions.md decks/calculus-1/02-limits.md
ocdeck convert decks/calculus-1/01-functions.md -o functions.tsv
ocdeck stats decks/calculus-1/01-functions.md decks/calculus-1/02-limits.md
```

`validate` catches empty fronts/backs, missing `A:` sections, duplicate questions, and unclosed `$...$` / `$$...$$` before they reach Anki, with `file:line` pointers. `convert` refuses to write output while errors exist (pass `--force` to override, `--keep-dollar` to keep `$` delimiters).

## Roadmap

- [x] v0.1 — Markdown → Anki TSV converter with validation; Functions + Limits decks (60 cards)
- [x] Derivatives deck (definition, rules, chain rule) following the same sequence
- [ ] Cloze-deletion card support
- [ ] `.apkg` export (one-click import, no TSV step)
- [x] Applications of derivatives deck (extrema, Mean Value Theorem, related rates, optimization)
- [ ] Integrals
- [ ] Community-contributed decks for other subjects using the same format

New topic decks land roughly weekly. Watch the repo or check [CHANGELOG.md](CHANGELOG.md) for releases.

## Contributing

Card fixes, clearer explanations, and new cards are all welcome — see [CONTRIBUTING.md](CONTRIBUTING.md). The short version: edit the Markdown in `decks/`, run `ocdeck validate` on it, regenerate the TSV, and open a pull request. If you spot a wrong answer, that's the most valuable issue you can file.

## License

MIT — see [LICENSE](LICENSE). Use the decks in your class, your app, or your own fork; attribution appreciated, not required.
