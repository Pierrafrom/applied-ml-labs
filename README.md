# applied-ml-labs

Assignments for **DVA263 Applied Machine Learning**: three graded written assignments sharing one Python environment.

| Assignment   | Topic                                                      | Data                  | Folder                                                                       |
| ------------ | ---------------------------------------------------------- | --------------------- | ---------------------------------------------------------------------------- |
| INL1 (1.5 p) | Supervised models: Naive Bayes, Random Forest, SVM         | FIFA 18 players       | [`inl1-supervised-comparison/`](inl1-supervised-comparison/)                 |
| INL2 (1 p)   | Unsupervised: hierarchical clustering, DBSCAN, PCA / t-SNE | Credit card customers | [`inl2-unsupervised-segmentation/`](inl2-unsupervised-segmentation/)         |
| INL3 (2 p)   | Neural networks and CNN                                    | MNIST                 | [`inl3-neural-networks-deep-learning/`](inl3-neural-networks-deep-learning/) |

## Quickstart

Requires [uv](https://docs.astral.sh/uv/) (it installs Python 3.12 itself).

```bash
uv sync                        # create .venv, install pinned dependencies
uv run python -m applied_ml    # hello world for the three assignments
uv run pytest                  # tests and coverage
```

Open a `*.ipynb` in VS Code or Jupyter and select the `.venv` kernel. Datasets: see [`data/README.md`](data/README.md).

## Documentation

- [`docs/workflow.md`](docs/workflow.md): working method, from experiments to the 4-page report.
- [`docs/decisions/`](docs/decisions/): architecture decision records ([0001](docs/decisions/0001-repository-structure.md): repository structure).
- [ADR 0003](docs/decisions/0003-lightweight-process-for-coursework.md): lightweight process for coursework.
- [ADR 0002](docs/decisions/0002-latex-report-toolchain.md) and `latex/`: LaTeX report toolchain.
- Each assignment folder: `README.md` (brief), `PLAN.md` (steps; INL1 for now), `NOTES.md` (decision log).
- `resources/course/`: course PDF (shared reference).
