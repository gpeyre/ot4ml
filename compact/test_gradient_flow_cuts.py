"""Check the published chapter and a fresh compact extraction."""

import unittest

from generate_compact import LATEX, OUT_SECTIONS, compact_section, parse_heading
from editorial import OMITTED_TOPICS


class CompactGradientFlowTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        name = "wasserstein-gradient-flows.tex"
        cls.versions = [
            (OUT_SECTIONS / name).read_text(),
            compact_section(LATEX / "sections" / name),
        ]

    def test_selected_topics(self):
        for text in self.versions:
            headings = [parse_heading(s) for s in text.splitlines()]
            self.assertFalse(OMITTED_TOPICS["wasserstein-gradient-flows"] & {h[1] for h in headings if h})
            self.assertEqual(len([h for h in headings if h and h[0] == "subsection"]), 5)
            self.assertNotIn("def-higher-order-vertical-derivatives", text)
            self.assertNotIn("prop-hwi-inequality", text)

    def test_flow_formulas(self):
        for text in self.versions:
            for formula in (
                r"\begin{tabular}", r"\label{eq:linear-func}",
                r"v_t=-\Wgrad f(\alpha_t)",
                r"-\Wgrad f(\alpha_X)(x_i)=-n\nabla_{x_i}F(X)",
                r"\partial_t\rho_t=\diverg(\rho_t\nabla\log\rho_t)=\Delta\rho_t",
                r"=\Delta\rho_t+\diverg(\rho_t\nabla V)",
                r"2\int\nabla_x k(x,y)\,\d(\alpha-\beta)(y)",
                r"e^{-2\kappa t}(h(x_0)-h_\star)",
            ):
                self.assertIn(formula, text)
            self.assertLess(text.index(r"h:\RR^d\to\RR"), text.index(r"\label{def-wasserstein-pl}"))

    def test_pl_counterexamples_keep_their_proofs(self):
        labels = ("prop-pl-distance-variance", "prop-holley-stroock", "cor-pl-perturbed-gaussian")
        for label in labels:
            marker = r"\label{" + label + "}"
            blocks = []
            for text in self.versions:
                self.assertEqual(text.count(marker), 1)
                block = text.split(marker)[1].split(r"\end{proof}")[0]
                self.assertIn(r"\begin{proof}", block)
                blocks.append(block)
            self.assertEqual(*blocks, msg=label)

    def test_entropy_section_keeps_the_implication_and_rates(self):
        for text in self.versions:
            section = text.split(r"\paragraph{Logarithmic Sobolev inequalities.}", 1)[1]
            section = section.split(r"\subsection{", 1)[0]
            for formula in (r"\nabla^2 V\succeq\lambda\Id",
                            r"\sqrt{2\lambda}", r"\bigr)^{1/2}",
                            r"e^{-2\lambda t}", r"e^{-\lambda t}", r"V_0''=1"):
                self.assertIn(formula, section)
            self.assertIn("sufficient, not necessary", section)
            self.assertNotIn("prop-gaussian-log-sobolev-ot", text)
