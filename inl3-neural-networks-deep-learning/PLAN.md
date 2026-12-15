# INL3 plan

Lightweight plan (see [ADR 0003](../docs/decisions/0003-lightweight-process-for-coursework.md)). Reasoning and decisions live in [`NOTES.md`](NOTES.md); the work happens in the two working notebooks, copies of the instructor templates (`templates/` stays pristine). Deadline: Monday 2026-12-21, 11:59 (Canvas).

**Problem.** Classify the 10 digits of MNIST (60,000 training and 10,000 test images of 28 x 28 pixels) with two model families: a dense neural network on hand-extracted edge features (Sobel), and a CNN on the raw images.

**Who writes what.** Decided 2026-12-14: Claude writes the notebooks and drafts the report; the author takes every decision (QCM, logged in `NOTES.md`). The report's AI-use section must say so.

## Setup (done)

- [x] Working copies of the two templates: `DVA263_INL3_1_Neural_Networks.ipynb` and `DVA263_INL3_1_Deep_Learning_CNN.ipynb` (only change: unused `import cv2` removed, OpenCV is not installed)
- [x] TensorFlow 2.21 on CPU works, MNIST downloads through `tf.keras.datasets`
- [x] Report skeleton in the IEEE layout of INL1 and INL2
- [x] Deliverable (decided 2026-12-14, checked against the Canvas assignment page the same day: one `online_upload` submission, any file type, no rubric): the two completed notebooks plus one report `DVA263_INL3_1.pdf`, in one zip

## Steps

- [x] 1. Plumbing in `src/applied_ml/inl3/` with tests (`tests/inl3/`): gradient-magnitude edge features (float Sobel, both axes, image by image), the stratified split, the classification scores; inlined in each notebook for submission, as in INL1 and INL2. Training time is measured in the notebooks (wall time of `fit` over the epochs run), no separate helper
- [x] 2. Neural network notebook: fill the template's tasks (load, visualize, `prepare_data`, `build_model`, `compile_and_train` with both callbacks, `plot_metrics`, `evaluate_and_confusion_matrix`), then the 12-run MLP grid on Sobel features, the raw-pixel ablation, the test evaluation of the selected model
- [x] 3. CNN notebook: same for `build_cnn_model`, the 8-run CNN grid and the LeNet-5 baseline
- [x] 4. Each notebook saves its results (grid table, test metrics, per-digit F1, times, per-epoch curves) to `report/results/` (git-ignored) for the report tables
- [x] 5. Figures: training curves of the selected models, confusion matrices, grid summary, a few misclassified digits
- [x] 6. Replace the instructor's long instruction strings by short task comments, then remove the temporary lint exemption in `pyproject.toml`
- [x] 7. `NOTES.md` complete, report written (IEEE layout, 4 pages max, AI-use section matching who wrote what), executed copies in `executed/`, submission zip

## Decisions to respect

- The test set (10,000 images) is only used for the final evaluation, never for choosing hyperparameters: a validation split is carved from the training set.
- One seed for NumPy and TensorFlow (`keras.utils.set_random_seed`), logged, so runs are reproducible.
- Grids fixed in `NOTES.md` before running.
- CPU only (no GPU configured): keep epochs and grids small enough to run in minutes.

## Definition of done

The notebooks run top to bottom (`nbconvert --execute`), no `TODO` left in `NOTES.md`, `latex/compile.sh inl3` gives 4 pages at most, the temporary lint exemption for the INL3 notebooks in `pyproject.toml` is removed, submission copies in `submission/`.
