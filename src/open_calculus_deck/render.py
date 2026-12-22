"""Render cards as Anki-importable TSV.

The output uses Anki's text-import header directives so a plain
File -> Import in Anki creates the right decks and tags:

    #separator:tab
    #html:true
    #deck column:3
    #tags column:4
    <front>\t<back>\t<deck>\t<tag1 tag2>

LaTeX is preserved verbatim. By default ``$...$`` / ``$$...$$`` delimiters
are rewritten to Anki's MathJax delimiters ``\\(...\\)`` / ``\\[...\\]``
(the math inside is untouched); pass ``keep_dollar=True`` to keep the
dollar delimiters exactly as written.
"""

from __future__ import annotations

import html
import re

from .parser import Card

_DISPLAY = re.compile(r"(?<!\\)\$\$(.+?)(?<!\\)\$\$", re.DOTALL)
_INLINE = re.compile(r"(?<!\\)\$(.+?)(?<!\\)\$", re.DOTALL)
_BOLD = re.compile(r"\*\*(.+?)\*\*", re.DOTALL)
_CODE = re.compile(r"`([^`]+)`")


def _convert_math(text: str) -> str:
    text = _DISPLAY.sub(lambda m: r"\[" + m.group(1) + r"\]", text)
    text = _INLINE.sub(lambda m: r"\(" + m.group(1) + r"\)", text)
    return text


def field_to_html(text: str, keep_dollar: bool = False) -> str:
    """Convert one card field to the small HTML subset Anki renders."""
    # Protect math spans from HTML escaping / markdown rewriting: stash
    # them, escape the rest, then put them back (escaped only for <, >, &
    # so e.g. $x < 1$ still displays correctly in MathJax).
    stash: list[str] = []

    def _stash(match: re.Match) -> str:
        stash.append(match.group(0))
        return f"\x00{len(stash) - 1}\x00"

    protected = _DISPLAY.sub(_stash, text)
    protected = _INLINE.sub(_stash, protected)

    out = html.escape(protected, quote=False)
    out = _BOLD.sub(r"<b>\1</b>", out)
    out = _CODE.sub(r"<code>\1</code>", out)
    out = out.replace("\n", "<br>")

    for i, math in enumerate(stash):
        rendered = html.escape(math, quote=False)
        if not keep_dollar:
            rendered = _convert_math(rendered)
        out = out.replace(f"\x00{i}\x00", rendered)
    # \$ is an escaped literal dollar sign, not a math delimiter.
    return out.replace("\\$", "$")


def _tsv_field(text: str) -> str:
    # Tabs and newlines would break the TSV row; HTML already turned
    # newlines into <br>, so only stray tabs need neutralising.
    return text.replace("\t", "    ").replace("\r", "")


def render_tsv(cards: list[Card], keep_dollar: bool = False) -> str:
    lines = [
        "#separator:tab",
        "#html:true",
        "#deck column:3",
        "#tags column:4",
    ]
    for card in cards:
        front = _tsv_field(field_to_html(card.front, keep_dollar=keep_dollar))
        back = _tsv_field(field_to_html(card.back, keep_dollar=keep_dollar))
        deck = _tsv_field(card.deck)
        tags = " ".join(card.tags)
        lines.append(f"{front}\t{back}\t{deck}\t{tags}")
    return "\n".join(lines) + "\n"
