## Build and scope

From the repository root, run `make -C OT4ML print` for `OT4ML-print.pdf`, `make -C OT4ML full` for `OT4ML.pdf`, or `make -C OT4ML` for both. Both editions use `OT4ML/OT4ML.tex`; only the job name `OT4ML-print` activates the cuts. References, bibliography and index are built separately under `OT4ML/tmp/editions/`.

Both **Remove absolutely** and **Remove if needed** have been applied to print only. Numbers below refer to the full book; LaTeX renumbers the print edition. The notation table and index are retained. For new edits, use `\ifOTfull ... \else ... \fi` for blocks or `\OTedition{full}{print}` for short alternatives.

### Cambridge print layout

For the print build, place the publisher's `cambridge10by7.cls` in `OT4ML/` and run `make -C OT4ML print`. The Makefile installs an unmodified local copy as `cspmA.cls`, the name declared by the class. Both filenames are ignored by Git. The class is supplied separately by Cambridge; the online edition does not require it.

The class specifies a 384 by 582 TeX point text area (about 135 by 205 mm), with 10 pt body text on a 13 pt baseline. Its default sheet is A4. The print build centers the same text area on the intended 7 by 10 inch trim, without scaling. Long displays and figure grids reflow at the narrower width.

**Current print build:** 521 pages, 73 numbered sections and 120 figures. The same selection occupied 403 pages in the former A4 layout. The full online edition retains 498 A4 pages and 91 numbered sections. The 118-page increase in the print estimate is due to the layout change, not restored material.

**Print styling:** `ot4ml-print.sty` supplies the vector title illustration, run-in topic headings, definition and example styling, caption typography and panel layouts. Thirteen figures have print-specific arrangements. When regenerating the composite plots in Chapters 9, 10, 13 and 16, check that the panel crops still fall in the white gutters.

**Cambridge checks:** All 1,160 labels retained their numbers and matched their destination pages. All 6,005 internal links resolved, including 38 reading-guide links and 3,264 index links. MakeIndex accepted all 3,975 markers without warnings. All fonts are embedded. The rendered pages were checked for margin overflow and fragmented definition boxes. No overfull boxes, missing glyphs, unresolved references or undefined citations. The full edition reproduced the same text and line breaks in a separate build.

## Earlier checks after both rounds of cuts (A4)

- **Mathematical dependencies.** Checked the shortened statements and their later uses across all 16 chapters. The entries below record the local replacements, qualifications and redirected references. The personal review list at the end remains separate.
- **Navigation.** Verified all 5,678 internal PDF links, 1,160 labels and the contents destinations. Checked the 38 reading-guide links against the actual PDF links, and the 232 notation-table references against their destination pages. Checked the printed numbers of 1,121 labelled statements, headings, figures and equations against the text of the corresponding pages.
- **Build.** No undefined citations or references, duplicate labels, missing glyphs or overfull boxes. Both PDFs passed the structural check. The index revision left the text and pagination of every preceding page unchanged in both editions.

### Index review

Across the shared sources, 880 markers were renamed, regrouped or made more specific, 81 redundant markers were removed, 241 markers were added, and one was moved out of a display to prevent a duplicate heading. These 1,203 edits count source markers, not distinct concepts. The counts below treat each distinct heading and subheading path with a page reference as one entry.

| Edition | Distinct entries before | After | Index pages | Verified index links |
| --- | ---: | ---: | ---: | ---: |
| Print | 1,325 | 1,455 | 13 | 2,952 |
| Full | 1,692 | 1,801 | 16 | 3,606 |

MakeIndex accepted all 3,735 print markers and 4,466 full-edition markers without warnings. Parent headings without page numbers stay with their first subentry. The font size is unchanged.

## Earlier build (first group of cuts only)

**First print build:** 430 pages versus 498 in the full edition (68 pages saved, 30 above the approximate target). Both include the bibliography, notation table and index. The print edition has 75 numbered sections instead of 90. Both builds passed the reference and citation checks; all 248 labels dropped from print belong to the requested cuts. The extracted full-edition text matches the pre-edit PDF page for page.

The first consistency check kept the same cuts and page count. These figures describe the intermediate 430-page build.

- **Definitions.** Defined probability kernels at their first use in the triangular construction (Chapter 2), the rate comparison symbols and Fourier/Sobolev conventions in Chapter 10, and the product RKHS norm used by SVGD in Chapter 16. Identified the spatial projection in the momentum-flow discussion.
- **Notation table.** Added the Sinkhorn half-steps, the empirical rate and the attention field. Matched the ResNet and generator symbols to the text. Corrected the pointers for the Wasserstein space and gradient, the general GW cost update and SVGD.
- **Pagination.** Kept two section headings and four proposition labels with their text, including Proposition 10.5 on p. 183 in the reading guide. Suppressed three unused labels on unnumbered displays (Dudley test class, Sinkhorn Lagrangian and affine marginal constraints), in addition to the 248 labels removed with the cuts.
- **Verification.** Both editions rebuilt. All 5,980 internal PDF links resolve; all 1,218 print labels agree with their destination pages. Checked the 90 reading-guide links and 243 notation-table references separately. MakeIndex accepted all 3,788 entries. The full edition's extracted text still matches the pre-edit PDF page for page.

*** Remove absolutely ***

Remove Pseudo codes

- **Removed in print.** All 27 pseudocode blocks are omitted, including those inside omitted sections. This includes the box for Algorithm 8.3, but the general marginal-penalty formulation and its update equations remain. Redirected the reading guide and prose to formulas, figures or propositions. Supplied the missing initialization or iteration details for Hungarian matching, Birkhoff decomposition, auction, Laguerre ascent, cyclic Bregman projections, tensor and low-rank Sinkhorn, and DTW backtracking. The other algorithms were already described in the text.
- **Follow-up.** Chapters 8 and 9 now distinguish Sinkhorn cycles from individual projections: cycle $\ell$ ends at matrix iterate $\mathrm{P}^{(2\ell)}$. Matched the initial scaling to the dual normalization, explained log-domain stabilization, and used consistent half-step indices in the projection and dual-rate proofs.
- **Final check.** Restored the scan, restart and all-nonnegative stopping rule for concave matching. Specified auction initialization and the role of ties. Supplied the initial scalings for the generalized and unbalanced Sinkhorn updates, and excluded the unnormalized initial matrix from the even-step marginal claim. Stated the two GW subproblems in execution order. Specified the Douglas–Rachford starting point and positive step, and identified the affine projection including both endpoints.

4.4 Measure-to-Vector MapsonWassersteinSpace

- **Removed in print.** Removed the forward reference after compactness and replaced the particle-polynomial example in the guide with kernel sketching. Defined Wasserstein Lipschitz continuity locally in the gradient-flow chapter. The dependent higher-order approximation remark is omitted below.

4.5 Measure-to-Measure MapsonWassersteinSpace

- **Removed in print.** Updated the chapter opening and the transformer reading route. After the second cuts, Chapter 10 points forward to Chapter 16 for discrete self-attention. Chapter 16 introduces the formula, permutation equivariance, the mean-field map and the empirical-law identity together. Updated the notation pointer for the query, key and value matrices.
- **Follow-up.** Specified feature dimensions and corrected the outer product in linear attention. Replaced the compact-support restriction on mean-field attention by absolute integrability, so the Gaussian application is covered. Stated the exponential-moment condition used to differentiate the log-partition function.

8.10 Complex 𝜀

- **Removed in print.** Deleted the promise of a final section on complex temperatures from the chapter introduction. No downstream definition needed.

9.7 Continuous 𝜀-SinkhornFlow

- **Removed in print.** The introduction now ends with the Gaussian case. Removed the flow-specific entries from the notation table; the discrete convergence analysis remains.

10.3 BiasandVariance of OT

- **Removed in print.** Replaced the guide entry with entropic bias and redirected the chapter roadmap to sketching. Adjusted the empirical testing, minimax and minibatch discussions in Chapters 7, 10 and 16. Removed the notation used only in the decomposition.

Example 11.4 (Application to proliferating and dying cell populations).

- **Removed in print.** The reading guide and the Waddington-OT example in Chapter 3 now point to the general unbalanced formulation. The discrete example still explains the use of growth estimates.

11.3 QuotientWassersteinandWasserstein–Procrustes

- **Removed in print.** Updated the introduction, Bures and gluing cross-references, and point-cloud reading route. The comparison with GW in Chapter 13 now defines rigid motions and the distance between their orbits locally, with the justification needed for the comparison. Replaced the general quotient and registration notation rows with the orbit distance used there.

Coulomb cost and density-functionaltheory.

- **Removed in print.** No further repair needed. The multi-marginal discussion proceeds directly to the barycenter formulation.

Junction-treecontractionsinsideSinkhorn.

- **Removed in print.** Kept the preceding treewidth definition and examples, with a short literature pointer for efficient contractions. The tensor normalization rule still appears before this discussion.

12.4 Capacity-ConstrainedOptimalTransport

- **Removed in print.** Adjusted the chapter overview and removed the two capacity-specific notation entries. The separate density constraint for gradient flows remains.

13.4 QuantumOptimalTransport

- **Removed in print.** The chapter overview now leads to dynamic time warping. Removed the introductory quantum index entries and the notation specific to joint quantum states and their costs. Vector- and matrix-valued transport remains.

14.4 GeneralizedDynamicWassersteinDistances -> replace by a remark with bib references

- **Replaced in print.** A short cited remark after the path-space comparison describes mobility and kernelized actions. Chapter 13 gives the time-allocation argument for the triangle inequality locally. The SVGD discussion in Chapter 16 points to the new remark. Removed notation specific to the omitted actions.

14.5 NonlocalWasserstein Distances -> replace by a remark with bib references

- **Replaced in print.** A second cited remark explains graph fluxes, reversible chains and continuum jump kernels. Removed the nonlocal-action notation. The following section still develops dynamic unbalanced transport.
- **Follow-up.** Defined the relative densities and logarithmic mean in this remark and linked the gradient-flow discussion to it and to the retained dynamic unbalanced transport section.

14.7 VariationalMean FieldGames

- **Removed in print.** Updated the chapter roadmap and retained a transition from dynamic transport to gradient flows at the end of the chapter.

Remark 15.4 (Higher smoothness and faster particle-polynomial approximation).

- **Removed in print.** Kept higher-order vertical derivatives and their notation. Dropped the Taylor polynomial and the link to the removed particle-polynomial construction.
- **Follow-up.** Revised the introduction to vertical derivatives so it no longer promises the omitted approximation result.

Multi-species gradient flows.

- **Removed in print.** Removed the two multi-species notation entries. No other dependency required repair.

15.5 Generalized DynamicWasserstein Flows

- **Removed in print.** Updated the overview, the paragraph on other geometries of descent and the chapter conclusion. The Muon comparison disappeared with the spectral section in the second round. Removed the specialized minimization-oracle and preconditioner notation.

15.6 NonlocalWasserstein Flows

- **Removed in print.** Removed the promise of a later jump-flow section. The short nonlocal transport remark in Chapter 14 gives the entropy-flow connection and references.

15.7 DynamicUnbalancedOTand WFRFlows

- **Removed in print.** Removed the forward pointer from dynamic unbalanced transport and revised the gradient-flow roadmap. The reaction–transport geometry and its notation remain in Chapter 14.

16.3 MomentMeasures

- **Removed in print.** Updated the introduction and removed the corresponding notation row. The subsequent transformer discussion has its own introduction. The unrelated Gaussian moment-closure results remain.




*** Remove if needed ***

3.4 Cone of Convex Functions and Monge Gap

- **Removed in print.** Dropped the Monge-gap notation and the regression example from the reading guide. The classification example in Chapter 4 now points to Chapter 7 for the kernel space, where the reproducing identity is stated explicitly.

Continuous Lloyd flow.

- **Removed in print.** Kept the discrete Lloyd iteration, its Voronoi figure and the separate equal-weight particle calculation. The semi-discrete chapter also spells out the symmetric difference in its quantile-cell formula, since the earlier matching pseudocode is absent.

Mean-field limit and ultrafast diffusion.

- **Removed in print.** Omitted the continuum limit and its numerical illustration. The equal-weight descent leads directly to the one-dimensional quantization formula.

Algorithm 8.3: Generalized Sinkhorn for marginal penalties

- **Already omitted with the pseudocode.** Kept the marginal penalties, KL proximal formulas and scaling convention. Added a positive initialization and specified that the column step uses the updated row scaling.

Chapter 10: replace the following paragraphs by short remarks.

- **Lower bounds and minimax optimality.** Retained the scale of the small cubes and the distinction between estimating the law and estimating one transport value.
- **Leveraging smoothness.** Specified the periodic domain, Sobolev assumption, Fourier cutoff, bandwidth and use of the Kantorovich–Rubinstein norm for signed differences. The guide points to this remark. The notation table describes the unsmoothed empirical rate as an upper bound.
- **Sliced Wasserstein.** Retained the bounded-support estimate, including the independent direction-sampling error and the choice of as many directions as samples. Chapter 11 points back to it.
- **Sample complexity of estimating OT maps.** Stated the population hypotheses for the Brenier map and retained the KL-normalized barycentric estimator, its sample-point identity and the reference for rates. Chapter 12 and the notation table point to the surviving formula.

Positive features and complete positivity; positive sketches for Sinkhorn; connection with linear-time attention.

- **Merged into one remark in print.** Kept the finite Gram-matrix obstruction, the positivity needed in scaling and the attention application. Removed unused cone and mixing notation. The discrete attention formula now belongs to Chapter 16.

Infinitesimal SW geometry.

- **Replaced by a remark.** Explained why the original pairing is optimal for small times for distinct, moving atoms, and why projected sorting gives the same pairing almost everywhere. Retained the strict Gaussian comparison and its application to intrinsic length.

11.5 Spectral and Robust Wasserstein Distances

- **Removed in print.** Kept max-slicing defined independently. The Bures argument uses Procrustes; the GW discussion explains the direction of optimization over costs locally. Updated the chapter opening and notation table.

11.6 Conditional Wasserstein Distances

- **Removed in print.** Adjusted the gluing, Radon, weak transport and flow-matching discussions. Chapter 15 now defines the depth-preserving metric where it is used, including its moment assumption, almost-everywhere convention and triangle inequality. The table points there.

Wasserstein-over-Wasserstein and barycenters.

- **Replaced by a remark.** Kept the population minimization problem and the almost-sure consistency of equal-weight barycenters with a unique minimizer on a compact space. Chapter 13 still distinguishes a barycenter from a mixture. Removed the unused empirical-law notation.

Toward central limit theorems on Wasserstein space.

- **Replaced by a remark.** Kept the bounded-interval argument for independent draws using the average of quantiles in the squared Wasserstein problem, and references for special higher-dimensional cases.

Regularity and the Monge–Ampère equation.

- **Replaced by a remark in Chapter 2.** Retained the change-of-variables identity under smooth invertibility, the distinction between convexity and smoothness, and sufficient regularity assumptions. The later gradient-flow argument still has the determinant formula.

Space-saving displays

- **Chapter 4, triangle inequality.** Set the glued coupling estimate and Minkowski step on two lines, preserving the marginal identities.
- **Chapter 12, barycenter Sinkhorn updates.** Put the column update on the first line and the geometric mean and row updates on the second. Supplied the initial row scalings and redirected references to the former third equation to the second. That merge accounts for the only label lost outside the specified cuts in this round.



*** A relire par moi

KL mass–shape separation. -> relire cette partie

11.2 Sliced Wasserstein Distances -> fuse the two paragraph "Sphericalaveraging. " and  "One-dimensionalprojections." with a single title, for instance "One dimensinoal projections and Sliced Wasserstein distance"


"12.4.1 DifferentiatingOTlosses
This subsection records the sensitivity formulas used when the cost or the marginals are learned
from data." -> remove this 
12.4.2 InverseOptimalTransport -> turn it into a paragraph
(there should be no more subsection in this section)

12.6.1 MartingaleOptimalTransport -> should be a section 

Example15.10(Applicationtosingle-cellgradient-flowmodels).  --> should be put before to illstrate an example of application of wasserstein flows



=== TODO ===

15.3 FunctionalInequalities viaOptimalTransport -> this needs to be integrated in the previous section, for instance "Holley–Stroock bounded perturbation principle" as a way to have PL without strong convexity

====

Pseudocode (27 algorithms)	~6
Index	16
Notation table	8
Total	~30

Track subsection
