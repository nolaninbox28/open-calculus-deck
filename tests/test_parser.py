import unittest

from open_calculus_deck.parser import parse_markdown, validate_cards
from open_calculus_deck.render import field_to_html, render_tsv

SAMPLE = r"""\
# Calculus I

Intro prose outside cards is ignored.

## Functions

### Q: What is the domain of $f(x) = \sqrt{x-2}$?
A: Need $x - 2 \ge 0$, so the domain is $[2, \infty)$.
Tags: function, domain

---

### Q: Evaluate the limit.
$$\lim_{x \to 0} \frac{\sin x}{x}$$
A: $1$. The angle must be in **radians**.
Tags: limit trig

## Calculus I::Limits::Continuity

### Q: When is $f$ continuous at $a$?
A: When $\\lim_{x \\to a} f(x) = f(a)$ (and both sides exist).
"""


class ParseTest(unittest.TestCase):
    def test_deck_hierarchy_and_tags(self):
        cards, errors = parse_markdown(SAMPLE, source="sample.md")
        self.assertEqual(errors, [])
        self.assertEqual(len(cards), 3)
        self.assertEqual(cards[0].deck, "Calculus I::Functions")
        self.assertEqual(cards[0].tags, ["function", "domain"])
        # H2 containing :: is a full deck path, not nested again.
        self.assertEqual(cards[2].deck, "Calculus I::Limits::Continuity")
        self.assertEqual(cards[2].tags, [])

    def test_multiline_front_and_latex_preserved(self):
        cards, _ = parse_markdown(SAMPLE)
        self.assertIn(r"$$\lim_{x \to 0} \frac{\sin x}{x}$$", cards[1].front)
        self.assertIn(r"\sqrt{x-2}", cards[0].front)

    def test_missing_answer_is_an_error(self):
        cards, errors = parse_markdown("# D\n\n### Q: No answer here?\n")
        self.assertEqual(len(cards), 1)
        self.assertTrue(any("missing its 'A:'" in str(e) for e in errors))

    def test_empty_back_is_an_error(self):
        _, errors = parse_markdown("# D\n\n### Q: Q?\nA:\n")
        self.assertTrue(any("empty back" in str(e) for e in errors))

    def test_card_before_deck_heading_is_an_error(self):
        _, errors = parse_markdown("### Q: Q?\nA: A.\n")
        self.assertTrue(any("before any deck heading" in str(e) for e in errors))

    def test_duplicate_fronts_detected(self):
        text = "# D\n\n### Q: Same?\nA: One.\n\n### Q: same?\nA: Two.\n"
        cards, errors = parse_markdown(text, source="dup.md")
        self.assertEqual(errors, [])
        dup_errors = validate_cards(cards)
        self.assertEqual(len(dup_errors), 1)
        self.assertIn("duplicate card front", str(dup_errors[0]))
        self.assertIn("dup.md:3", str(dup_errors[0]))

    def test_unclosed_math_detected(self):
        text = "# D\n\n### Q: What is $x + 1?\nA: Unknown.\n"
        cards, _ = parse_markdown(text)
        errors = validate_cards(cards)
        self.assertTrue(any("unclosed $...$" in str(e) for e in errors))


class RenderTest(unittest.TestCase):
    def test_mathjax_delimiters_and_html(self):
        html = field_to_html("Need $x < 2$ and **care**.\nSecond line.")
        self.assertEqual(html, r"Need \(x &lt; 2\) and <b>care</b>.<br>Second line.")

    def test_escaped_dollar_is_literal(self):
        self.assertEqual(field_to_html(r"Costs \$3, or $x$ dollars"), r"Costs $3, or \(x\) dollars")

    def test_keep_dollar(self):
        self.assertEqual(field_to_html("$x^2$", keep_dollar=True), "$x^2$")

    def test_display_math(self):
        self.assertEqual(field_to_html(r"$$\frac{1}{2}$$"), r"\[\frac{1}{2}\]")

    def test_tsv_headers_and_columns(self):
        cards, errors = parse_markdown(SAMPLE)
        self.assertEqual(errors, [])
        tsv = render_tsv(cards)
        lines = tsv.splitlines()
        self.assertEqual(
            lines[:4],
            ["#separator:tab", "#html:true", "#deck column:3", "#tags column:4"],
        )
        self.assertEqual(len(lines), 4 + 3)
        for row in lines[4:]:
            self.assertEqual(len(row.split("\t")), 4)
        self.assertIn("Calculus I::Functions", lines[4])
        self.assertTrue(lines[4].endswith("function domain"))


if __name__ == "__main__":
    unittest.main()
