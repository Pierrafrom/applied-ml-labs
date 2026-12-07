# 0001. One repository, one environment, one folder per assignment

Date: 2026-11-10. Status: accepted.

## Context

Three graded assignments (INL1 supervised, INL2 unsupervised, INL3 deep learning) share tooling and course material, but have separate datasets, notebooks and reports. They are done in a group.

## Decision

- A single `uv` environment at the repository root (`pyproject.toml`, `uv.lock`), Python 3.12. TensorFlow (INL3) has no wheel for newer interpreters on every platform, so the version is capped at `<3.13`.
- One top-level folder per assignment holding its brief (`README.md`), notebook, decision log (`NOTES.md`).
- Shared code in one package `src/applied_ml/`, so a helper written for INL1 is reusable in INL2.
- Datasets in `data/`, not versioned. Personal course notes were kept in `resources/course/` until 2026-12-07; they are now local only (git-ignored, removed from history), since they reproduce course slides.
- Notebook outputs are stripped before commit.

## Alternatives rejected

- One virtual environment per assignment: heavier (TensorFlow duplicated), no benefit since dependency sets do not conflict.
- Versioning datasets in git or DVC: 16 MB of third-party CSV does not justify DVC; `data/README.md` records the source and SHA-256 checksums instead. Deviation from the global ML rule (DVC) accepted for coursework.
- PyTorch instead of TensorFlow: the instructor's INL3 templates use `tensorflow.keras`.

## Consequences

- Adding a dependency affects all assignments; run `uv sync` after every pull.
- Datasets must be fetched manually (see `data/README.md`).
