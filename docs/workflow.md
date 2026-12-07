# Working method: from experiments to a 4-page report

Each assignment is an **experiment-driven ML study**: the grade rests on justified choices and honest evaluation, not on a final accuracy number. The right working mode is therefore *notebook for the narrative, package for reusable code, decision log for the reasoning*. The report is assembled from the log, never reconstructed from memory.

## Process level: lightweight

Coursework does not follow the global spec-driven and test-first defaults ([ADR 0003](decisions/0003-lightweight-process-for-coursework.md)): a one-page plan, a decision log, tests only for plumbing, inline `assert` sanity checks in notebooks. The notebooks are skeletons: cells still to write contain `TODO`; the reasoning goes in `NOTES.md`, the notebook keeps short conclusions.

## The artifacts per assignment

| Artifact                     | Role                                                     | Rule                                                                              |
| ---------------------------- | -------------------------------------------------------- | --------------------------------------------------------------------------------- |
| `DVA263_INLx_Group_Id.ipynb` | Single narrative, cells ordered like the report sections | Runs top to bottom from a clean kernel; one `RANDOM_STATE` constant               |
| `src/applied_ml/`            | Reusable code (loading, cleaning, plotting, evaluation)  | Moved out of the notebook as soon as it is used twice; tested in `tests/`         |
| `NOTES.md`                   | Decision log, sections mirror the report outline         | Written when the decision is made: decision, why, alternatives rejected, evidence |
| `report/` (local)            | Report sources, figures and tables                       | Not versioned (git-ignored); only the final report PDFs are committed             |

## Loop for every experiment

1. Write the question and the expected outcome in `NOTES.md` (run log, new row).
1. Run it in the notebook.
1. Record the result, including failures, and the decision it triggers (what was kept, what was rejected and why).
1. Commit (`feat`/`docs` scope = assignment, e.g. `docs(inl1): log SVM kernel choice`).

## Rules that protect the validity of results

- **Split first, fit later.** Hold out the test set before any fitting; scaling, imputation, encoding and feature selection live in a scikit-learn `Pipeline` fitted on training folds only (no leakage). Touch the test set once, for the final numbers.
- **Seeds fixed and recorded.** Same `RANDOM_STATE` everywhere; note the library versions (`uv.lock` pins them).
- **Compare models fairly.** Same split, same metrics, same tuning budget; report mean and spread over folds, not one lucky run.
- **Baseline first.** A trivial model (majority class, k-means with a fixed k, a small MLP) anchors every comparison.
- **Justify with numbers.** Every hyperparameter in the report cites the grid/plot that supports it (k-distance plot for DBSCAN `eps`, validation curve, learning curve).

## Report assembly (max 4 pages)

The brief asks for the same outline every time: problem formulation, sampling, hyperparameters, model selection, metrics, results (tables and graphs), discussion. `NOTES.md` follows that outline, so writing the report is selecting and compressing, with the evidence already pointed to. Page budget guideline: approach 1.5 pages, results 1.5 pages, discussion 1 page. The report is written in English in LaTeX, in `<assignment>/report/` (the final PDF is committed; the source, figures and tables are git-ignored).

### Compiling (local only)

The LaTeX sources are git-ignored: only the final PDFs are versioned, so the commands below work on the author's machine, not on a fresh clone (see [ADR 0002](decisions/0002-latex-report-toolchain.md), amendment of 2026-12-07). The code that produces every figure and table is in the notebooks and can be re-run from a clone.

The shared preamble `latex/dva-report.sty` derives from the global `cours-latex` preamble; compilation runs in the `cours-latex:latest` Docker image (no local TeX Live), see [ADR 0002](decisions/0002-latex-report-toolchain.md).

```bash
latex/compile.sh inl1                   # -> inl1-*/report/DVA263_INL1_1.pdf (group id 1)
GROUP_ID=2 latex/compile.sh inl1        # override the group id in the output name
```

The script fails with a warning when the PDF exceeds 4 pages.

## Submission

The committed notebook has its outputs stripped (pre-commit `nbstripout`). For submission: restart the kernel, run all cells, and export the executed notebook under the required name `DVA263_INLx_<real group id>` (`uv run jupyter nbconvert --to notebook --execute --output <name> <notebook>`, plus HTML if useful) together with the report PDF.
