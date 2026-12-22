# Contributing

Thanks for helping make these decks better. The most valuable contributions,
in order:

1. **Correctness fixes** — a wrong answer or a misleading explanation.
2. **Clarity fixes** — same math, easier to learn from.
3. **New cards** — especially traps and worked mini-examples for topics
   already covered, or the next topic in the Calculus I sequence.

## Card style

- One idea per card. If the back needs three paragraphs, split the card.
- Fronts ask a question a student would actually face; backs explain *why*,
  not just the final answer. Call out the trap explicitly when there is one.
- LaTeX for all math: `$...$` inline, `$$...$$` for display. `\$` for a
  literal dollar sign.
- Tag every card with its topic (`function`, `limit`, ...) plus specifics
  (`domain`, `trap`, `continuity`, ...). Reuse existing tags when they fit.

## Workflow

```bash
# edit a source file in decks/, then:
ocdeck validate decks/calculus-1/01-functions.md decks/calculus-1/02-limits.md
ocdeck convert decks/calculus-1/01-functions.md -o decks/calculus-1/01-functions.tsv
ocdeck convert decks/calculus-1/01-functions.md decks/calculus-1/02-limits.md \
    -o decks/calculus-1/calculus-1.tsv
PYTHONPATH=src python3 -m unittest discover -s tests
```

Commit the Markdown source **and** the regenerated TSV together, so the
downloadable decks never drift from the source. Then open a pull request
describing what changed and why.

## Code contributions

The converter is intentionally dependency-free Python (standard library
only). Please keep it that way, and add a test in `tests/` for any behavior
change.
