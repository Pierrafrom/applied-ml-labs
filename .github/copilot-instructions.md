# Copilot Instructions — applied-ml-labs

## Project summary

Solo coursework for DVA263 Applied Machine Learning: three assignments (INL1 supervised comparison on FIFA 18, INL2 clustering of credit card customers, INL3 neural networks and CNN on MNIST) in one repository. Each ends in code plus a max 4-page report.

## Tech stack

- Language: Python 3.12 (`>=3.11,<3.13`, capped by TensorFlow wheels), dependencies managed with `uv`.
- Key dependencies: pandas (tabular data), scikit-learn (models, pipelines, metrics, clustering, PCA/t-SNE), TensorFlow/Keras (INL3 only), matplotlib and seaborn (figures).
- Tools: ruff (lint and format), mypy strict, pytest with coverage, nbstripout, pre-commit.

## Code conventions

- Plumbing lives in `src/applied_ml/`; modeling code is written by the author in the notebooks. Do not complete cells marked `TODO`.
- All preprocessing goes inside a scikit-learn `Pipeline` so it is fitted on training folds only — because fitting a scaler or imputer on the full data leaks test information and invalidates reported metrics.
- One `RANDOM_STATE` constant, passed to every splitter, model and sampler — results must be reproducible for the report.
- Google-style docstrings in English on every public function; full type hints.

Preferred:

```python
pipeline = Pipeline([("scale", StandardScaler()), ("model", SVC())])
scores = cross_val_score(pipeline, X_train, y_train, cv=cv)
```

Avoid:

```python
X_scaled = StandardScaler().fit_transform(X)  # fitted before the split
```

- `X`, `X_train`, `y` are the accepted ML names; do not rename them.

## Project structure

- `inl1-supervised-comparison/`, `inl2-unsupervised-segmentation/`, `inl3-neural-networks-deep-learning/`: each has a `README.md` (the brief), a `DVA263_INLx_Group_Id.ipynb` notebook and a `NOTES.md` decision log.
- `inl3-*/templates/`: instructor notebooks, never modify.
- `data/`: datasets, not versioned, raw files are immutable.
- `docs/workflow.md`, `docs/decisions/`: method and ADRs.

## Tests

- pytest, names `test_<behavior>_<condition>`, only for plumbing in `src/` (loading, cleaning, helpers); modeling code lives in notebooks and is not unit-tested.

## Security

- No secrets in code; environment variables only. Never commit datasets or notebook outputs.
