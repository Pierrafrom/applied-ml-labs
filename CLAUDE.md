# DVA263 Applied Machine Learning: assignments INL1-INL3

Coursework repo (group work). Three graded written assignments, each = code + max 4-page report, named `DVA263_INLx_Group_Id`.

- Layout, method and rationale: `docs/workflow.md`, `docs/decisions/0001-repository-structure.md`. Brief of each assignment: `<assignment folder>/README.md`.
- One shared `uv` env (Python 3.12, TensorFlow, scikit-learn, pandas). `uv sync`, then `uv run ...`. Notebooks use the `.venv` kernel.
- Notebooks are exploration; reusable logic goes to `src/applied_ml/` with tests. Outputs are stripped on commit (nbstripout); never load a notebook with outputs into context.
- Every modeling decision goes in the assignment's `NOTES.md` at the time it is made (decision, why, alternatives rejected, evidence): the report is assembled from it. Keep it updated when changing the analysis.
- Datasets live in `data/` (not versioned, see `data/README.md`); never edit raw CSV. INL3 uses `tf.keras.datasets.mnist`. Instructor notebooks in `inl3-*/templates/` stay pristine.
- Open points are marked `[NEEDS CLARIFICATION]` in the briefs. No GPU configured (CPU TensorFlow is enough for MNIST).
