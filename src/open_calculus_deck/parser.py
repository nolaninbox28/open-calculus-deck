"""Parse Markdown flashcard sources into cards.

Source format (see README.md for the full spec):

    # Calculus I                  <- H1: root deck
    ## Functions                  <- H2: subdeck (Calculus I::Functions)

    ### Q: What is a function?    <- card front starts here
    (optional extra front lines, LaTeX welcome)
    A: A rule that assigns ...    <- card back starts here
    (optional extra back lines)
    Tags: function, definition    <- optional, comma or space separated

    ---                           <- optional card separator

Headings deeper than H2 (####, ...) are treated as plain text lines so
they can appear inside a card. An H2 that already contains ``::`` is used
as a full deck path instead of being nested under the H1.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field


@dataclass
class Card:
    front: str
    back: str
    deck: str
    tags: list[str] = field(default_factory=list)
    source: str = ""
    line: int = 0  # 1-based line of the "### Q:" marker


@dataclass
class ParseError:
    message: str
    source: str = ""
    line: int = 0

    def __str__(self) -> str:
        where = self.source or "<input>"
        if self.line:
            where = f"{where}:{self.line}"
        return f"{where}: {self.message}"


_H1 = re.compile(r"^#\s+(.+?)\s*$")
_H2 = re.compile(r"^##\s+(.+?)\s*$")
_CARD_START = re.compile(r"^###\s+Q:\s?(.*)$")
_ANSWER = re.compile(r"^A:\s?(.*)$")
_TAGS = re.compile(r"^Tags:\s*(.+)$", re.IGNORECASE)
_SEPARATOR = re.compile(r"^\s*---+\s*$")
_TAG_SPLIT = re.compile(r"[,\s]+")


def _clean(text: str) -> str:
    """Trim leading/trailing blank lines, keep interior structure."""
    lines = text.split("\n")
    while lines and not lines[0].strip():
        lines.pop(0)
    while lines and not lines[-1].strip():
        lines.pop()
    return "\n".join(lines).strip()


def parse_markdown(text: str, source: str = "") -> tuple[list[Card], list[ParseError]]:
    """Parse one Markdown document. Returns (cards, errors)."""
    cards: list[Card] = []
    errors: list[ParseError] = []

    root_deck = ""
    deck = ""

    # Current card being accumulated.
    cur: dict | None = None
    section: str | None = None  # "front" | "back" | None

    def flush() -> None:
        nonlocal cur, section
        if cur is None:
            return
        front = _clean("\n".join(cur["front"]))
        back = _clean("\n".join(cur["back"]))
        card = Card(
            front=front,
            back=back,
            deck=cur["deck"],
            tags=cur["tags"],
            source=source,
            line=cur["line"],
        )
        cards.append(card)
        if not front:
            errors.append(ParseError("card has an empty front (question)", source, cur["line"]))
        if not cur["saw_answer"]:
            errors.append(
                ParseError("card is missing its 'A:' answer section", source, cur["line"])
            )
        elif not back:
            errors.append(ParseError("card has an empty back (answer)", source, cur["line"]))
        if not cur["deck"]:
            errors.append(
                ParseError(
                    "card appears before any deck heading (# or ##)", source, cur["line"]
                )
            )
        cur = None
        section = None

    for lineno, raw in enumerate(text.splitlines(), start=1):
        line = raw.rstrip("\n")

        m = _CARD_START.match(line)
        if m:
            flush()
            cur = {
                "front": [m.group(1)],
                "back": [],
                "tags": [],
                "deck": deck,
                "line": lineno,
                "saw_answer": False,
            }
            section = "front"
            continue

        # Deck headings end any open card. Check H2 before H1 is not needed
        # (the regexes are anchored), but a "### Q:" was handled above.
        m2 = _H2.match(line)
        if m2 and not line.startswith("###"):
            flush()
            title = m2.group(1).strip()
            if "::" in title:
                deck = title
            elif root_deck:
                deck = f"{root_deck}::{title}"
            else:
                deck = title
            continue

        m1 = _H1.match(line)
        if m1 and not line.startswith("##"):
            flush()
            root_deck = m1.group(1).strip()
            deck = root_deck
            continue

        if _SEPARATOR.match(line):
            flush()
            continue

        if cur is None:
            # Prose outside cards (introductions etc.) is ignored.
            continue

        ma = _ANSWER.match(line)
        if ma and section == "front":
            cur["saw_answer"] = True
            cur["back"].append(ma.group(1))
            section = "back"
            continue

        mt = _TAGS.match(line)
        if mt and section == "back":
            tags = [t for t in _TAG_SPLIT.split(mt.group(1).strip()) if t]
            cur["tags"] = tags
            section = None  # anything after Tags: until next card is ignored
            continue

        if section == "front":
            cur["front"].append(line)
        elif section == "back":
            cur["back"].append(line)

    flush()
    return cards, errors


def _normalise_front(front: str) -> str:
    return re.sub(r"\s+", " ", front.strip().lower())


def _math_delimiter_errors(card: Card) -> list[ParseError]:
    """Flag unclosed $...$ / $$...$$ in front or back."""
    errors: list[ParseError] = []
    for label, text in (("front", card.front), ("back", card.back)):
        # \$ is a literal dollar sign, not a delimiter.
        text = text.replace("\\$", "")
        # Remove display math first, then count remaining single dollars.
        without_display = text.replace("$$", "")
        if text.count("$$") % 2 != 0:
            errors.append(
                ParseError(f"unclosed $$...$$ display math in card {label}", card.source, card.line)
            )
        elif without_display.count("$") % 2 != 0:
            errors.append(
                ParseError(f"unclosed $...$ inline math in card {label}", card.source, card.line)
            )
    return errors


def validate_cards(cards: list[Card]) -> list[ParseError]:
    """Cross-card validation: duplicates and math delimiter balance."""
    errors: list[ParseError] = []
    seen: dict[str, Card] = {}
    for card in cards:
        key = _normalise_front(card.front)
        if key:
            if key in seen:
                first = seen[key]
                errors.append(
                    ParseError(
                        "duplicate card front "
                        f"(first seen at {first.source or '<input>'}:{first.line})",
                        card.source,
                        card.line,
                    )
                )
            else:
                seen[key] = card
        errors.extend(_math_delimiter_errors(card))
        for tag in card.tags:
            if any(ch in tag for ch in "\t\n"):
                errors.append(ParseError(f"invalid tag {tag!r}", card.source, card.line))
    return errors
