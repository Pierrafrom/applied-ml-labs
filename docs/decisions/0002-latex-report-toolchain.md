# 0002. LaTeX reports built with the shared cours-latex Docker image

Date: 2026-11-10. Status: accepted.

## Context

Each assignment needs a report of at most 4 pages, delivered as PDF with a fixed file name. The global config already provides a LaTeX stack: a Docker image (`cours-latex:latest`, TeX Live full, LuaLaTeX, minted) and a French course-notes preamble.

## Decision

- Reports are LaTeX, in English, in `<assignment>/report/` (`main.tex`, `figures/`, compiled PDF). Only the final PDFs are committed (see the amendment of 2026-12-07).
- One shared preamble `latex/dva-report.sty`, derived from the global `cours-preamble` (same fonts, palette, minted and link styles) but built on `scrartcl` with English babel, compact margins and no glossary or theorem boxes, which a 4-page report does not need.
- `latex/compile.sh <inlN>` runs `latexmk` (LuaLaTeX, shell-escape) in the Docker image, names the PDF `DVA263_INLx_<GROUP_ID>.pdf` through `-jobname`, and fails above 4 pages.
- The image is never built implicitly (several minutes, several GB). Build once with `docker build -t cours-latex:latest <claude-code-config>/docker/latex/`.

## Alternatives rejected

- Using `cours-preamble.sty` as is: French, book class, chapter headers; wrong fit for a 4-page English article.
- Copying the preamble into each report folder: three drifting copies.
- Overleaf or Word: the global config already standardizes on Dockerized LaTeX, and the repo keeps source, figures and PDF together.

## Consequences

- `dva-report.sty` can drift from the global preamble; re-sync deliberately if the global one changes.

## Amendment (2026-11-27)

The INL1 report switched to the IEEE conference template (`IEEEtran`, two columns), the most common convention for engineering course reports, at the author's choice. Under LuaLaTeX, IEEEtran asks for the Type 1 family `ptm`: `main.tex` maps every family it uses to TeX Gyre Termes (`NFSSFamily`, `\rmdefault`, `\@IEEESAVESTATEfontfamily`) and balances the last page with `balance`. The INL2 and INL3 reports use the same layout; `dva-report.sty` stays available as the shared preamble.

- Compilation needs Docker running and the image present.

## Amendment (2026-12-07)

The LaTeX sources, figures and exported tables of the reports are no longer versioned: `**/report/*` is git-ignored, except the final PDFs (`DVA263_INLx_1.pdf` and `_fr.pdf`). Reason: keep the repository a code repository (GitHub language statistics counted the LaTeX files as a large share of it). History was rewritten once to drop the `report/` sources from every commit; a backup bundle was kept outside the repository. The sources stay on the author's machine, and `latex/compile.sh` still builds them there.

Consequence, stated in the README: a fresh clone reproduces all the code and every figure and table of the reports (the notebooks write them to the git-ignored `report/` folders), but not the report PDFs themselves.
