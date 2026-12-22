"""Command line interface: convert / validate / stats."""

from __future__ import annotations

import argparse
import sys
from collections import Counter
from pathlib import Path

from . import __version__
from .parser import Card, ParseError, parse_markdown, validate_cards
from .render import render_tsv


def _load(paths: list[str]) -> tuple[list[Card], list[ParseError]]:
    cards: list[Card] = []
    errors: list[ParseError] = []
    for path in paths:
        text = Path(path).read_text(encoding="utf-8")
        file_cards, file_errors = parse_markdown(text, source=path)
        cards.extend(file_cards)
        errors.extend(file_errors)
    errors.extend(validate_cards(cards))
    return cards, errors


def _report_errors(errors: list[ParseError]) -> None:
    for err in errors:
        print(f"error: {err}", file=sys.stderr)


def cmd_convert(args: argparse.Namespace) -> int:
    cards, errors = _load(args.inputs)
    if errors and not args.force:
        _report_errors(errors)
        print(
            f"convert: {len(errors)} error(s); fix them or pass --force",
            file=sys.stderr,
        )
        return 1
    if errors:
        _report_errors(errors)
    tsv = render_tsv(cards, keep_dollar=args.keep_dollar)
    if args.output == "-":
        sys.stdout.write(tsv)
    else:
        Path(args.output).write_text(tsv, encoding="utf-8")
        print(f"wrote {len(cards)} card(s) to {args.output}", file=sys.stderr)
    return 0


def cmd_validate(args: argparse.Namespace) -> int:
    cards, errors = _load(args.inputs)
    if errors:
        _report_errors(errors)
        print(f"validate: FAILED ({len(errors)} error(s), {len(cards)} card(s))", file=sys.stderr)
        return 1
    print(f"validate: OK ({len(cards)} card(s), no errors)")
    return 0


def cmd_stats(args: argparse.Namespace) -> int:
    cards, errors = _load(args.inputs)
    if errors:
        _report_errors(errors)
        return 1
    print(f"cards: {len(cards)}")
    print("decks:")
    for deck, count in sorted(Counter(c.deck for c in cards).items()):
        print(f"  {deck}: {count}")
    tag_counts = Counter(tag for c in cards for tag in c.tags)
    if tag_counts:
        print("tags:")
        for tag, count in sorted(tag_counts.items()):
            print(f"  {tag}: {count}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="ocdeck",
        description="Convert Markdown flashcards to Anki-importable TSV.",
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    sub = parser.add_subparsers(dest="command", required=True)

    p_convert = sub.add_parser("convert", help="convert Markdown source(s) to Anki TSV")
    p_convert.add_argument("inputs", nargs="+", help="Markdown flashcard source file(s)")
    p_convert.add_argument("-o", "--output", default="-", help="output TSV path (default: stdout)")
    p_convert.add_argument(
        "--keep-dollar",
        action="store_true",
        help="keep $...$ / $$...$$ delimiters instead of Anki MathJax \\(...\\) / \\[...\\]",
    )
    p_convert.add_argument(
        "--force",
        action="store_true",
        help="write output even if validation reports errors",
    )
    p_convert.set_defaults(func=cmd_convert)

    p_validate = sub.add_parser("validate", help="check sources for errors and duplicates")
    p_validate.add_argument("inputs", nargs="+", help="Markdown flashcard source file(s)")
    p_validate.set_defaults(func=cmd_validate)

    p_stats = sub.add_parser("stats", help="print card counts per deck and tag")
    p_stats.add_argument("inputs", nargs="+", help="Markdown flashcard source file(s)")
    p_stats.set_defaults(func=cmd_stats)

    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
