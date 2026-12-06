"""Check the compact-only entropic cuts without regenerating other chapters."""

import re
import unittest

from editorial import OMITTED_TOPICS, repair_dependencies, trim_topics
from generate_compact import (
    LATEX, OUT_SECTIONS, SECTION_NAMES, _scan_bracketed, compact_section, parse_heading,
)


class EntropicCutsTests(unittest.TestCase):
    def test_requested_topics_stay_removed(self):
        for name in ("sinkhorn", "sinkhorn-advanced"):
            for text in ((OUT_SECTIONS / f"{name}.tex").read_text(),
                         compact_section(LATEX / "sections" / f"{name}.tex")):
                headings = [parse_heading(line.strip()) for line in text.splitlines()]
                self.assertFalse(OMITTED_TOPICS[name] & {h[1] for h in headings if h})
                self.assertNotIn("[Closed-form Gibbs coupling]", text)
                self.assertNotIn("prop-large-epsilon-expansion", text)
                self.assertNotIn("prop-small-epsilon-expansion", text)

    def test_neighbors_are_preserved(self):
        text = (OUT_SECTIONS / "sinkhorn.tex").read_text()
        for label in ("eq-entropic-generic", "eq-continuous-sinkhorn-iteration",
                      "sec-dual-sinkhorn", "def-sinkhorn-divergence"):
            self.assertIn(label, text)
        generated = compact_section(LATEX / "sections/sinkhorn.tex")
        self.assertIn("par-entropic-semi-relaxed", generated)
        text = (OUT_SECTIONS / "sinkhorn-advanced.tex").read_text()
        for title in ("Bregman Point of View", "Monotone Point of View",
                      "Sublinear Robust Rate", "Linear Hilbert Metric Rate"):
            self.assertIn(title, text)

    def test_current_pdf_sources_have_no_dangling_references(self):
        text = "\n".join((OUT_SECTIONS / f"{name}.tex").read_text() for name in SECTION_NAMES)
        labels = set(re.findall(r"\\label\{([^}]+)\}", text))
        for match in re.finditer(r"\\eqllead\{", text):
            _, pos = _scan_bracketed(text, match.end() - 1, "{", "}")
            label, _ = _scan_bracketed(text, pos, "{", "}")
            labels.add(label)
        refs = set(re.findall(r"\\(?:eqref|ref|pageref)\{([^}]+)\}", text))
        refs.update(re.findall(r"\\hyperref\[([^]]+)\]", text))
        self.assertFalse(refs - labels, sorted(refs - labels))

    def test_dependency_repairs_survive_regeneration(self):
        for name in SECTION_NAMES:
            text = compact_section(LATEX / "sections" / f"{name}.tex")
            for label in ("prop-small-epsilon-expansion", "cor-gaussian-sinkhorn-divergence",
                          "eq-gibbs-pushforward-target", "eq-phi-soft-c-transform",
                          "sec-sinkhorn-other-regularizers"):
                self.assertNotRegex(text, r"\\(?:eqref|ref)\{" + re.escape(label) + r"\}")

    def test_editing_is_idempotent(self):
        for name in ("sinkhorn", "sinkhorn-advanced", "statistical-ot", "transportation-models"):
            text = (OUT_SECTIONS / f"{name}.tex").read_text()
            again = repair_dependencies(trim_topics(text, name, parse_heading)).rstrip() + "\n"
            self.assertEqual(again, text)


if __name__ == "__main__":
    unittest.main()
