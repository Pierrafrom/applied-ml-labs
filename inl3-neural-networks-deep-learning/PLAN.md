# INL3 plan

Lightweight plan (see [ADR 0003](../docs/decisions/0003-lightweight-process-for-coursework.md)). Reasoning and decisions live in [`NOTES.md`](NOTES.md); the work happens in the two working notebooks, copies of the instructor templates (`templates/` stays pristine). Deadline: Monday 2026-12-21, 11:59 (Canvas).

**Problem.** Classify the 10 digits of MNIST (60,000 training and 10,000 test images of 28 x 28 pixels) with two model families: a dense neural network on hand-extracted edge features (Sobel), and a CNN on the raw images.

**Who writes what.** To be decided at the start of the implementation (as for INL1 and INL2, the report's AI-use section must match what happens).

## Setup (done)

- [x] Working copies of the two templates: `DVA263_INL3_1_Neural_Networks.ipynb` and `DVA263_INL3_1_Deep_Learning_CNN.ipynb` (only change: unused `import cv2` removed, OpenCV is not installed)
- [x] TensorFlow 2.21 on CPU works, MNIST downloads through `tf.keras.datasets`
- [x] Report skeleton in the IEEE layout of INL1 and INL2
- [ ] [NEEDS CLARIFICATION] what exactly to submit, see `README.md`

## Steps

- [ ] 1. Neural network notebook: load, visualize, `prepare_data` (edge features, normalization, flattening, one-hot), `build_model`, `compile_and_train` (with callbacks), `plot_metrics`, `evaluate_and_confusion_matrix`
- [ ] 2. CNN notebook: same pipeline with normalization and a `(28, 28, 1)` input, `build_cnn_model`
- [ ] 3. Hyperparameter study for each family (grids fixed in `NOTES.md` before running), validation split carved from the training set, test set scored once per final model
- [ ] 4. Comparison tables and figures (training curves, confusion matrices, accuracy and F1 per class)
- [ ] 5. `NOTES.md` complete, report written (IEEE layout, 4 pages max) and compiled

## Decisions to respect

- The test set (10,000 images) is only used for the final evaluation, never for choosing hyperparameters: a validation split is carved from the training set.
- One seed for NumPy and TensorFlow (`keras.utils.set_random_seed`), logged, so runs are reproducible.
- Grids fixed in `NOTES.md` before running.
- CPU only (no GPU configured): keep epochs and grids small enough to run in minutes.

## Definition of done

The notebooks run top to bottom (`nbconvert --execute`), no `TODO` left in `NOTES.md`, `latex/compile.sh inl3` gives 4 pages at most, the temporary lint exemption for the INL3 notebooks in `pyproject.toml` is removed, submission copies in `submission/`.
