"""Editorial choices specific to the compact notes, not to the full book."""

from __future__ import annotations

import re
from pathlib import Path


OMITTED_TOPICS = {
    "matching": {
        "Concave costs on the line.",
        "Flat directions for the linear cost.",
        "Optimal transport on the circle.",
        "Hungarian Algorithm",
    },
    "monge": {
        "Polar factorization.",
        r"Poincar\'e disk.",
        "Twist condition.",
        "Ma--Trudinger--Wang curvature.",
        "Norms on cumulative functions.",
        "OT on trees.",
        "Triangular rearrangements.",
        "Alternate formulation of the Bures metric.",
    },
    "kantorovich": {
        "Axiomatic characterization of the relaxation.",
        "Cone of Convex Functions and Monge Gap",
        r"\texorpdfstring{$c$}{c}-Cyclical Monotonicity",
    },
    "sinkhorn": {
        "Special closed-form solution.",
        "Large-temperature expansion.",
        "Small-temperature expansion for smooth densities.",
        "Marginal-Dependent Problems",
        "Heat Kernels and Hopf--Cole Transforms",
        "Other Convex Regularizers",
        r"Complex \texorpdfstring{$\epsilon$}{epsilon}",
    },
    "sinkhorn-advanced": {
        "Local Convergence Analysis and Acceleration",
        "Entropic Optimal Transport between Gaussians",
        r"Continuous \texorpdfstring{$\varepsilon$}{epsilon}-Sinkhorn Flow",
    },
    "wasserstein-gradient-flows": {
        "Optional higher-order variations and approximation.",
        "Metric derivative and curves of maximal slope.",
        "Linear functionals.",  # Folded into the first-variation and particle examples.
        "Stochastic particles and McKean--Vlasov limits.",
        "Gradient flows under density constraints.",
        "Multi-species gradient flows.",
        "Other geometries of descent.",
        "Geodesically convex constraints.",
        r"Wasserstein Kurdyka--{\L}ojasiewicz inequalities.",
        "Convexity and curvature.",
        "The HWI bridge.",
        "Consequences of the HWI bridge.",
        "Brunn--Minkowski and isoperimetry.",
        r"Pr\'ekopa--Leindler.",
        "Gaussian logarithmic Sobolev inequality.",
        r"Poincar\'e as a linearized Wasserstein--PL inequality.",
        "Talagrand's transport-entropy inequality.",
        "Generalized Dynamic Wasserstein Flows",
        "Nonlocal Wasserstein Flows",
        "Dynamic Unbalanced OT and WFR Flows",
        "Second-Order Momentum Flows",
    },
}

HUNGARIAN_SENTENCE = (
    r"The Hungarian algorithm solves the assignment problem exactly in $O(n^3)$ "
    r"operations by maintaining feasible dual potentials and augmenting a matching "
    r"along edges where the dual constraint is tight."
)


def trim_topics(text: str, chapter: str, parse_heading) -> str:
    """Remove whole heading scopes, including their labels and proofs."""
    omitted = OMITTED_TOPICS.get(chapter, set())
    levels = {"section": 1, "subsection": 2, "subsubsection": 3, "paragraph": 4}
    out = []
    skipped_level = None
    for line in text.splitlines():
        heading = parse_heading(line.strip())
        if heading:
            command, title, _ = heading
            level = levels[command]
            if skipped_level is not None and level <= skipped_level:
                skipped_level = None
            if title in omitted:
                skipped_level = level
                if title == "Hungarian Algorithm":
                    out.extend(["", HUNGARIAN_SENTENCE, ""])
        if skipped_level is None:
            out.append(line)
    text = "\n".join(out)
    if chapter == "monge":
        text = re.sub(
            r"\\begin\{prop\}\[Bobkov--Ledoux cumulative formula\].*?\\end\{proof\}\s*",
            "",
            text,
            flags=re.DOTALL,
        )
    if chapter == "sinkhorn":
        # Older generated notes have no heading before this proposition.
        # Remove its proof and the following Gibbs/Gaussian illustration too.
        text = re.sub(
            r"\\begin\{prop\}\[Closed-form Gibbs coupling\].*?"
            r"(?=\\paragraph\{|\\subsection\{|\Z)",
            "",
            text,
            flags=re.DOTALL,
        )
    if chapter == "sinkhorn-advanced":
        text = text.replace(
            "Positivity must then be imposed explicitly in each marginal constraint by defining",
            r"For the quadratic generator $\Phi(\P)=\norm{\P}_{\mathrm F}^2/2$ on the full matrix space, positivity must be imposed explicitly in each marginal constraint by defining",
        )
        # The omitted regularizer section supplied the generalized transforms.
        # Keep the monotone argument self-contained for classical Sinkhorn.
        text = re.sub(
            r"\\paragraph\{Generalized Sinkhorn maps\.\}.*?"
            r"(?=\\paragraph\{Monotone convergence for generalized Sinkhorn\.\})",
            lambda _: r"""\paragraph{Sinkhorn maps.}
For $\epsilon>0$, use the continuous soft transforms of Definition~\ref{def-continuous-soft-c-transform}. One full cycle acting on the first potential is
\eql{\label{eq-generalized-sinkhorn-map}
\mathcal A(f)\eqdef\big(f^{c,\epsilon}\big)^{\bar c,\epsilon}.
}
\begin{prop}[Sinkhorn maps are topical]\label{prop-phi-double-soft-transform-monotone}
Let $\Xx,\Yy$ be compact, let $c$ be continuous, and let the marginals be probability measures. Each soft transform on continuous potentials is order reversing and additively anti-homogeneous:
\[
g\leq g'\Longrightarrow g^{\bar c,\epsilon}\geq {g'}^{\bar c,\epsilon},
\qquad (g+s)^{\bar c,\epsilon}=g^{\bar c,\epsilon}-s.
\]
The analogous identities hold for $f\mapsto f^{c,\epsilon}$. Hence $\mathcal A$ is topical and $\norm{\mathcal A(f)-\mathcal A(h)}_V\leq\norm{f-h}_V$.
\end{prop}
\begin{proof}
In the log-integral formula~\eqref{eq-soft-c-cont-f}, increasing $g$ increases the integral and therefore decreases its negative logarithm. Adding $s$ to $g$ multiplies the integral by $e^{s/\epsilon}$, so the transform decreases by $s$. The other block is identical. Composing the two transforms gives a topical map, and Proposition~\ref{prop-topical-variation-nonexpansive} gives the variation estimate.
\end{proof}
""",
            text,
            flags=re.DOTALL,
        )
        text = text.replace("Monotone convergence for generalized Sinkhorn.",
                            "Monotone convergence for Sinkhorn.")
        text = text.replace("Monotone convergence of generalized Sinkhorn cycles",
                            "Monotone convergence of Sinkhorn cycles")
        text = text.replace(
            r"Suppose that the assumptions of Proposition~\ref{prop-phi-double-soft-transform-monotone} hold, that the selected transforms are finite valued, and that $\mathcal A_\phi$ has a fixed point",
            r"Fix $\epsilon>0$ and suppose that $\mathcal A$ has a fixed point",
        )
        text = text.replace(r"\mathcal A_\phi", r"\mathcal A")
        text = text.replace(r"^{\bar c,\epsilon,\phi}", r"^{\bar c,\epsilon}")
        text = text.replace("every selected one-sided transform", "every one-sided soft transform")
    if chapter == "wasserstein-gradient-flows":
        text = gradient_flow_notes(text)
    return text


def gradient_flow_notes(text: str) -> str:
    """Keep the compact classroom examples intact, including their table."""
    examples = (Path(__file__).parent / "teaching/gradient-examples.tex").read_text()
    heading = r"^\\(?:paragraph|subsubsection|subsection|section)\{"
    # This edition studies only entropy in the functional-inequalities section.
    text = re.sub(
        r"(\\subsection\{Functional Inequalities via Optimal Transport\}\n(?:\\label\{[^}]+\}\n)?).*?(?=^\\paragraph\{)",
        lambda m: m[1] + "Here we apply the Wasserstein--PL inequality to relative entropy and its flow toward equilibrium.\n\n",
        text, flags=re.M | re.S,
    )
    blocks = re.split(r"(?=^\\paragraph\{)", examples, flags=re.M)
    for block in filter(str.strip, blocks):
        title = block.split("}", 1)[0] + "}"
        old = re.escape(title)
        if title.startswith(r"\paragraph{Vertical derivatives"):
            old += "|" + re.escape(r"\paragraph{Vertical derivatives (first- and higher-order variations).}")
        text, count = re.subn(
            rf"^(?:{old}).*?(?={heading}|\Z)", lambda _: block.strip() + "\n",
            text, flags=re.M | re.S,
        )
        if count != 1:
            raise ValueError(f"Expected one compact heading for {title}, found {count}")

    text = re.sub(
        r"(\\paragraph\{Convergence: the Wasserstein--PL viewpoint\.\}\n).*?(?=\\begin\{defn\})",
        lambda m: m[1] + r"""For a differentiable objective $h:\RR^d\to\RR$ with finite infimum $h_\star$, the Euclidean Polyak--{\L}ojasiewicz (PL) inequality is
\[
 \tfrac12\norm{\nabla h(x)}^2\geq\kappa\bigl(h(x)-h_\star\bigr)\qquad(\kappa>0).
\]
Every stationary point is therefore a global minimizer. Along the gradient flow~\eqref{eq:grad-flow-classical}, the chain rule gives $\frac{\d}{\d t}(h(x_t)-h_\star)=-\norm{\nabla h(x_t)}^2\leq-2\kappa(h(x_t)-h_\star)$. Hence the energy gap is at most $e^{-2\kappa t}(h(x_0)-h_\star)$, without any convexity assumption.

On Wasserstein space, replace the gradient norm by the descending slope
$|\partial f|(\alpha)=\limsup_{\eta\to\alpha,\,\eta\ne\alpha}(f(\alpha)-f(\eta))_+/\Wass_2(\alpha,\eta)$
at points of finite energy. In the smooth setting this is $\norm{\Wgrad f(\alpha)}_{L^2(\alpha)}$.
""", text, flags=re.S,
    )
    text = re.sub(
        r"(\\begin\{prop\}\[Curvature implies logarithmic Sobolev\].*?\\end\{prop\}\s*\\begin\{proof\}).*?\\end\{proof\}",
        lambda m: m[1] + r"""
For $f(\alpha)=\KL(\alpha|\beta)$, Proposition~\ref{prop-kl-gibbs-geodesic-convexity} gives $\lambda$-geodesic convexity, so Proposition~\ref{prop-strong-geodesic-convexity-implies-pl} gives $\lambda$-PL. The minimum $f(\beta)$ is zero, and the squared Wasserstein slope is the relative Fisher information~\eqref{eq-relative-fisher-information}: for smooth positive densities this follows by integrating the squared relative score. Approximation gives the inequality on the finite Fisher-information domain.
\end{proof}""", text, flags=re.S,
    )
    text = text.replace(" The transport proof below uses the HWI inequality just established.", "")
    text = text.replace(
        r"is a global Wasserstein gradient flow satisfying the full energy-dissipation identity",
        r"is a locally absolutely continuous Wasserstein gradient flow with $f(\alpha_0)<+\infty$, locally absolutely continuous energy, and the full energy-dissipation identity",
    )
    speed = r"For an absolutely continuous Wasserstein curve, write $|\dot\alpha_t|_{\Wass_2}=\lim_{s\to t}\Wass_2(\alpha_s,\alpha_t)/|s-t|$ for its speed, defined for almost every $t$."
    at = r"\begin{prop}[Finite metric length from dissipation]"
    if speed not in text:
        text = text.replace(at, speed + "\n" + at)
    text = text.replace(
        "If one assumes only the metric energy-dissipation inequality for a curve of maximal slope,",
        r"If one assumes only $\frac12\int_s^t|\dot\alpha_r|_{\Wass_2}^2\,\d r\le f(\alpha_s)-f(\alpha_t)$,",
    )
    text = re.sub(
        r" In the metric theory of curves of maximal slope,.*?additional factor \$\\sqrt2\$\.",
        r" Under the weaker inequality, the same argument gives the additional factor $\\sqrt2$.",
        text, flags=re.S,
    )
    return text


def repair_gradient_flow_pointers(text: str) -> str:
    """Redirect uses of Chapter 15 material omitted from the teaching edition."""
    for old, new in {
        r" The associated spectral gradient flows and their connection with the Muon algorithm are studied in Section~\ref{sec-normalized-spectral-wasserstein-dynamics}.":
            r" Its dynamic transport formulation is given in Definition~\ref{def-dynamic-spectral-wasserstein}.",
        r" The consequences for entropy dynamics and fractional PDE examples are developed in Section~\ref{sec-nonlocal-wasserstein-pdes}.": "",
        r"The logarithmic mean \(\theta\) defined in~\eqref{eq-logarithmic-mean} is the mobility selected so that the entropy calculus later recovers exactly the Markov evolution; see Proposition~\ref{prop-discrete-markov-entropy-gradient}.":
            r"The logarithmic mean \(\theta\) in~\eqref{eq-logarithmic-mean} links entropy to the Markov evolution.",
        r"by Proposition~\ref{prop-density-cap-geodesic-convex}, so the cap does not alter that geodesic":
            r"by the concavity of $\det^{1/d}$ along the displacement interpolation, so the cap does not alter that geodesic",
        r"; see Definition~\ref{def-metric-derivative-ac-curve} for the general metric formulation": "",
    }.items():
        text = text.replace(old, new)
    return text


def repair_dependencies(text: str) -> str:
    """Keep later arguments readable after omitting their former prerequisites."""
    text = repair_gradient_flow_pointers(text)
    replacements = {
        "Consequently, a minimizer\n"
        r"\(\be_\epsilon\in\uargmin{\be}\MK_\c^\epsilon(\al,\be)\)":
            r"The raw entropic cost generally does not vanish on the diagonal; subtracting its self-costs removes this bias.",
        r"\(\mathcal I_{\rm geo}(\alpha,\beta)<+\infty\) as in Proposition~\ref{prop-small-epsilon-expansion}":
            r"\(\mathcal I_{\rm geo}(\alpha,\beta)\eqdef\int_0^1\int_{\RR^d}"
            r"\norm{\nabla\log\rho_t(x)}^2\rho_t(x)\,\d x\,\d t<+\infty\), "
            r"where \(\rho_t\,\d x=((1-t)\Id+tT)_\sharp\alpha\) is the quadratic displacement interpolation",
        r"The debiased Sinkhorn row uses the notation of Corollary~\ref{cor-gaussian-sinkhorn-divergence}: for Gaussian inputs,":
            r"For Gaussian inputs, define the smoothed covariance term \(\Bb_\epsilon^2\) by",
        r"For the Sinkhorn row, Corollary~\ref{cor-gaussian-sinkhorn-divergence} gives the closed Gaussian formula as a squared mean displacement plus the smoothed Bures term \(\Bb_\epsilon^2\).":
            r"For the Sinkhorn row, the Gaussian cost separates into the squared mean displacement and the covariance term \(\Bb_\epsilon^2\) defined above.",
        r"Its second marginal is the output $\be_\epsilon$ in~\eqref{eq-gibbs-pushforward-target}, generally different from $\be$.":
            r"Its second marginal has density \(y\mapsto\int k_\epsilon(x,y)/Z_\epsilon(x)\,\d\al(x)\) with respect to $\be$, and generally differs from $\be$.",
        r"Proposition~\ref{prop-assignment-dual-certificate} shows that":
            r"complementary slackness (Proposition~\ref{prop-discrete-complementary-slackness}) shows that",
        r"The second is the dual lower bound of Proposition~\ref{prop-assignment-dual-certificate}, applied to the feasible pair $(\gD^{\bar\C},\gD)$:":
            r"The second follows by summing the feasible dual inequalities $(\gD^{\bar\C})_i+\gD_j\leq\C_{i,j}$ against any optimal assignment:",
        r"The Bures term is jointly convex by Proposition~\ref{prop-bures-metric-convex},":
            r"The squared Bures term is jointly convex,",
        r"$c_{M^\star}$ satisfies the twist condition of Definition~\ref{def-twist-condition};":
            r"the map $y\mapsto\nabla_x c_{M^\star}(x,y)$ is injective for every $x$;",
    }
    for old, new in replacements.items():
        text = text.replace(old, new)
    # Do not leave the Gaussian-flow proof using an undefined spectral primitive
    # from the removed Gaussian entropic-OT section.
    text = re.sub(
        r"To compute this gradient, set .*?This proves the displayed closed form for \\\(G_\\epsilon\\\)\.",
        lambda _: r"""To verify the covariance gradient directly, Gaussian regression in the cross coupling gives conditional mean \(\bar m+M_\epsilon(x-m)\), where
\[
M_\epsilon=\bar\Sigma^{1/2}\tau_\epsilon(B_{\Sigma,\bar\Sigma}^{1/2})B_{\Sigma,\bar\Sigma}^{-1/2}\bar\Sigma^{1/2}.
\]
In the self coupling the conditional mean is \(m+\tau_\epsilon(\Sigma)(x-m)\). Differentiating the quadratic-cost soft transform gives twice $x$ minus twice the conditional mean. Subtracting the self potential from the cross potential therefore gives the affine Wasserstein gradient
\(2(m-\bar m)+2[\tau_\epsilon(\Sigma)-M_\epsilon](x-m)\),
which proves the displayed formula for \(G_\epsilon\).""",
        text,
        flags=re.DOTALL,
    )
    # This variance-decomposition proof does not require the omitted
    # cyclical-monotonicity section and also covers sources with atoms.
    text = re.sub(
        r"(\\begin\{prop\}\[Barycentric projection of a quadratic optimal plan\]"
        r".*?\\end\{prop\})\s*\\begin\{proof\}.*?\\end\{proof\}",
        lambda match: match.group(1) + "\n" + r"""\begin{proof}
Write $b=\bar T_\pi$ and $\bar\beta=b_\sharp\alpha$. Let $\gamma$ be the law of $(b(X),Y)$ when $(X,Y)\sim\pi$, and disintegrate it as $\gamma(\d z,\d y)=\bar\beta(\d z)\gamma_z(\d y)$. The tower property gives $\int y\,\d\gamma_z(y)=z$ for $\bar\beta$-almost every $z$.

For any $\eta\in\Couplings(\alpha,\bar\beta)$, the measure $\eta(\d x,\d z)\gamma_z(\d y)$ has an $(x,y)$-marginal in $\Couplings(\alpha,\beta)$. Expanding the square and using the conditional mean gives its cost as
\[
    \int\norm{x-z}^2\,\d\eta(x,z)
    +\int\norm{y-z}^2\,\d\gamma(z,y).
\]
For the original plan $\pi$, the same decomposition holds with $\eta_0=(\Id,b)_\sharp\alpha$, because $\int y\,\d\pi_x(y)=b(x)$. The second term is independent of $\eta$. Thus a plan cheaper than $\eta_0$ would produce a plan cheaper than $\pi$, contradicting its optimality. Hence $\eta_0$ is optimal.
\end{proof}""",
        text,
        flags=re.DOTALL,
    )
    return text


def polish_context(text: str, chapter: str) -> str:
    """Restore short assumptions/introductions lost with figures and remarks."""
    if chapter == "matching":
        text = text.replace(
            r"$I_{\iota(1)}\leq\cdots\leq I_{\iota(N)}$.",
            r"$I_{\iota(1)}\leq\cdots\leq I_{\iota(N)}$. "
            r"For a target law $\beta$, assign the pixel of rank $k$ the intensity "
            r"$\cumul{\beta}^{-1}((k-1/2)/N)$, using the quantile function "
            r"of Definition~\ref{def-cdf-quantile}. "
            r"Stable sorting breaks ties between equal source intensities.",
        )
    if chapter != "monge":
        return text
    text = text.replace(
        "\\paragraph{Multivariate Gaussians.}\nIf",
        r"\paragraph{Multivariate Gaussians.} Consider two Gaussian laws and an affine transport candidate:",
    )
    text = text.replace(
        r"\paragraph{General measures.}",
        r"\paragraph{General measures.} "
        r"We write $\Mm(\X)$ for finite signed Borel measures on a metric space $(\X,d)$.",
    )
    text = text.replace(
        r"For the quadratic cost, the optimal map between an atomless source and an arbitrary target is the monotone rearrangement",
        r"On the real line, for the quadratic cost and finite second moments, the optimal map from an atomless source to an arbitrary target is the monotone rearrangement",
    )
    text = text.replace(
        r"\norm{\gamma(t)-\eta(t)}", r"\norm{\gamma(t)-\eta(t)}.",
    )
    text = text.replace(
        "It is written with the exponential map rather than vector-space subtraction:",
        r"For $c(x,y)=d_M(x,y)^2/2$, the optimal map is expressed using the exponential map:",
    )
    text = text.replace(
        "The contrast with Bures is especially visible near the boundary of the covariance cone. Fisher--Rao is different.",
        r"Rank-deficient covariances are at finite Bures distance, but at infinite Fisher--Rao distance.",
    )
    text = text.replace(
        r"In the coordinates~\eqref{eq-2x2-covariance-cone}, write $z=(t,u,v)$ and $z'=(t',u',v')$, and set",
        r"For $2\times2$ covariances, use $z=(t,u,v)$ with "
        r"$\Sigma(z)=2^{-1/2}\left(\begin{smallmatrix}t+u&v\\v&t-u\end{smallmatrix}\right)$ "
        r"and $t\geq\sqrt{u^2+v^2}$, and set",
    )
    return text
