# Compact Teaching Version

This directory contains the compact, bibliography-free teaching version of the
OT4ML manuscript. It is generated from the current sources in `OT4ML/` with
`generate_compact.py`, using a 10pt A4 layout, Palatino text and mathematics,
muted-blue run-in headings, and compact definition boxes.

The compact version is meant for lecture use: it follows the current chapter
order of the full book, mapping chapters to article sections that each start on
a new page, and preserves the
core mathematical statements, proofs and equations. It removes expansive
exposition, side remarks and examples, bibliographic citations, figures, tables,
the bibliography, the index, and the notation table from the full book.

## Build

```sh
python3 compact/generate_compact.py
cd compact
pdflatex -synctex=1 -interaction=nonstopmode -halt-on-error CourseOT-compact.tex
pdflatex -synctex=1 -interaction=nonstopmode -halt-on-error CourseOT-compact.tex
```

Run these commands from the repository root. The first command refreshes the
compact LaTeX source, and the two LaTeX passes refresh cross-references.

Check the compact-only topic selection, formula introductions and cross-references
with `python3 -m unittest discover -s compact -p 'test_*.py'`.

## Generator Policy

- preserve formal mathematical environments and proofs;
- start every chapter on a new page;
- follow the section order of `OT4ML/OT4ML.tex`;
- strip citations and omit the bibliography, index, figures, tables, remarks,
  and examples;
- remove extended background prose while retaining short formula introductions;
- apply the compact-only topic selection in `editorial.py`, without modifying
  the full manuscript;
- inline short unnumbered displayed equations when this saves vertical space.

LaTeX auxiliary files are ignored in this directory. Keep the generator, style
files, compact section files, generated source, and final
`CourseOT-compact.pdf` under version control.

## Entropic Chapters: Compact Selection

Chapter 8 omits the closed-form Gibbs coupling, large- and small-temperature
expansions, marginal-dependent problems, heat kernels and Hopf--Cole transforms,
other convex regularizers, and complex temperatures. Chapter 9 omits local
acceleration, Gaussian entropic transport, and the continuous Sinkhorn flow.
The retained monotone-convergence argument is specialized to ordinary KL
Sinkhorn, so it does not depend on the removed generalized regularizers.
Later uses of the integrated Fisher information and Gaussian covariance
gradient are made self-contained rather than referring to omitted results.
