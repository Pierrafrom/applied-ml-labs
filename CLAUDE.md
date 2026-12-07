# DVA263 Applied Machine Learning: assignments INL1-INL3

Coursework repo (solo, group id 1). Three graded written assignments, each = code + max 4-page report, named `DVA263_INLx_Group_Id`.

- Layout, method and rationale: `docs/workflow.md`, `docs/decisions/0001-repository-structure.md`. Brief of each assignment: `<assignment>/README.md`.
- One shared `uv` env (Python 3.12, TensorFlow, scikit-learn, pandas). `uv sync`, then `uv run ...`. Notebooks use the `.venv` kernel.
- Notebooks hold the modeling and the narrative; only plumbing goes to `src/applied_ml/` (with tests). Outputs are stripped on commit (nbstripout); never load a notebook with outputs into context.
- Every modeling decision goes in the assignment's `NOTES.md` at the time it is made (decision, why, alternatives rejected, evidence): the report is assembled from it. Keep it updated when changing the analysis.
- Datasets live in `data/` (not versioned, see `data/README.md`); never edit raw CSV. INL3 uses `tf.keras.datasets.mnist`. Instructor notebooks in `inl3-*/templates/` stay pristine.
- Open points are marked `[NEEDS CLARIFICATION]` in the briefs. No GPU configured (CPU TensorFlow is enough for MNIST).
- Reports: LaTeX in `<assignment>/report/` (English; only the final PDFs are versioned, the rest of `report/` is git-ignored), shared preamble `latex/dva-report.sty` (the three reports use the IEEE conference class `IEEEtran` instead, two columns, see ADR 0002), build with `latex/compile.sh inlN` through the `cours-latex:latest` Docker image (never build that image implicitly, it is heavy). Max 4 pages.
- **Process override (coursework, see ADR 0003): the global spec-driven development, systematic TDD and 80% coverage rules do NOT apply here.** No spec; per assignment a one-page `PLAN.md` plus `NOTES.md`. Tests only for plumbing in `src/applied_ml/` (data loading, leakage guards, score helpers). The author writes the modeling code in the notebooks (cells marked `TODO`): never fill them in unless asked; hints and review welcome.
