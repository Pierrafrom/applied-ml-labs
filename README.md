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

## Reproducibility

**What you can reproduce from a fresh clone:** all the code of INL1 and INL2. That is the unit tests, the executed notebooks, and every figure and table used in the reports (the notebooks write them to `<assignment>/report/`, which is git-ignored).

**What you cannot reproduce:** the reports themselves. Their LaTeX sources are not versioned, only the final PDFs are (`<assignment>/report/DVA263_INLx_1.pdf`, plus `_fr.pdf`). The reports quote the numbers that the notebooks and [`NOTES.md`](inl1-supervised-comparison/NOTES.md) files contain.

The datasets are not in the repository: download the course archives from Canvas into `data/archives/` and extract them as described in [`data/README.md`](data/README.md).

```bash
git clone https://github.com/Pierrafrom/applied-ml-labs.git && cd applied-ml-labs
uv sync
uv run pytest                                  # data loading, scoring and evaluation helpers

# INL1 (FIFA 18): full run, about 30 min on 16 cores
uv run jupyter nbconvert --to notebook --execute --inplace \
  inl1-supervised-comparison/DVA263_INL1_1.ipynb

# INL2 (customer segmentation): full run, about 5 min
uv run jupyter nbconvert --to notebook --execute --inplace \
  inl2-unsupervised-segmentation/DVA263_INL2_1.ipynb
```

Each notebook is self-contained: outside this repository it only needs the CSV files in a `data/` folder next to it. Results, decisions and run log: `NOTES.md` of each assignment folder. INL3 is in progress.

## Documentation

- [`docs/workflow.md`](docs/workflow.md): working method, from experiments to the 4-page report.
- [`docs/decisions/`](docs/decisions/): architecture decision records ([0001](docs/decisions/0001-repository-structure.md): repository structure).
- [ADR 0003](docs/decisions/0003-lightweight-process-for-coursework.md): lightweight process for coursework.
- [ADR 0002](docs/decisions/0002-latex-report-toolchain.md) and `latex/`: LaTeX report toolchain.
- Each assignment folder: `README.md` (brief), `PLAN.md` (steps; INL1 for now), `NOTES.md` (decision log).
- `resources/course/`: course PDF (shared reference).
