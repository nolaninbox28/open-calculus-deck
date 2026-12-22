"""Open Calculus Deck: Markdown flashcards -> Anki-importable TSV."""

__version__ = "0.1.0"

from .parser import Card, ParseError, parse_markdown, validate_cards

__all__ = ["Card", "ParseError", "parse_markdown", "validate_cards", "__version__"]
