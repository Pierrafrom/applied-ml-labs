# INL3 decision log

Working log for the INL3 report (max 4 pages). Sections mirror the report outline required by the brief, so the report is assembled from this file. Fill each section **when the decision is made**, not at the end. Method: [`docs/workflow.md`](../docs/workflow.md).

Files cited below under `report/` (figures, `.tex` tables, CSV) are written by the notebook and are git-ignored: running the notebook regenerates them. Of the report only the final PDFs are versioned; its LaTeX source is not.

## 1. Problem formulation

What is predicted/grouped, for whom, with which target/features, and why this question is interesting.

**Decision:** classify the 10 handwritten digits of MNIST (28 x 28 grey images) with two model families, as the brief and the two templates require: a dense neural network (MLP) on hand-extracted edge features, and a convolutional network (CNN) that learns its own features from the raw pixels. The question behind the comparison: how much does learning the features (CNN) bring over engineering them (Sobel edges + MLP), and at what cost (parameters, training time)?

**Why:** the brief asks for feature extraction, network architectures and their evaluation; the course's objective for the written assignments is the trade-off between models.

**Alternatives rejected:** a single model family (the brief asks for both); data augmentation or transfer learning (outside the course's chapters 21 to 24, little gain on MNIST).

**Evidence:** brief (`README.md`), templates, course chapters 21 to 24.

## 2. Sampling of training and test sets

Use of the 60,000 / 10,000 split, validation split carved from training, seed.

**Decision (2026-12-14, by the author):** keep the official split (60,000 training, 10,000 test images). Carve a **stratified 10% validation set** from the training images with `train_test_split(stratify=y, test_size=0.1, random_state=42)`: 54,000 images to fit, 6,000 to choose hyperparameters and to drive early stopping. The same split serves every model, and the test set is scored once per final model. One seed (`keras.utils.set_random_seed(42)` plus `tf.config.experimental.enable_op_determinism()`) for reproducible runs.

**Why:** validation scores must be comparable across runs, and the test set must not influence any choice. Keras' `validation_split` takes the last 10% of the array without shuffling or stratifying.

**Alternatives rejected:** Keras `validation_split=0.1` (unstratified tail of the array); 5-fold cross-validation (5 times the CPU cost for every setting).

## 3. Feature transformation

Normalization, flattening vs 2D input, any extraction/augmentation, and why per model family.

**Decision (2026-12-14, by the author):**

- **MLP:** edge features as the **gradient magnitude** sqrt(gx^2 + gy^2) of the Sobel filter along both axes, computed on float images, then divided by its theoretical maximum (4 x 255 x sqrt(2), about 1442, the response of a full-contrast step along both axes), flattened to 784 inputs. *Amended 2026-12-14 at implementation, approved by the author:* a fixed constant replaces the training-set maximum first planned: nothing is estimated from the data, so no leakage question arises, and it mirrors the template's division by 255, the largest possible pixel. The largest magnitude on the training images is 0.79 of that bound. The template's `extract_edge_features` keeps its name and call sites; only its body changes.
- **Ablation:** the best MLP configuration is also trained on raw pixels / 255, to measure what the edge features bring.
- **CNN:** pixels / 255, reshaped to (28, 28, 1), as the template instructs.
- Labels one-hot encoded (10 classes) for every model.

**Why:** the template's Sobel runs on uint8 images and only along the horizontal axis. The unsigned type drops every negative response (15% of the pixels on 2,000 training images) and 23% of the pixels differ from the float computation. The magnitude keeps edges of every orientation.

**Alternatives rejected:** keeping the template literally (information loss, documented as a finding instead); float Sobel along the horizontal axis only (misses horizontal strokes, which a 1, a 7 or a 4 depend on).

**Observation (setup, 2026-12-07), to decide before implementing:** the template's `extract_edge_features` applies `scipy.ndimage.sobel` on `uint8` images, whose output is `uint8` too. On 2,000 training images, 15% of the pixels have a negative Sobel response, which the unsigned type cannot hold, and 23% of the pixels differ from the clipped float computation. Options: keep the template as is (the instructor's pipeline), convert to float before Sobel, or use the gradient magnitude of both axes.

## 4. Architectures and hyperparameters

Neural network and CNN: layers, units/filters, activations, optimizer, learning rate, batch size, epochs, regularization; how and why chosen.

**Decision (2026-12-14, grids fixed before running):** common training settings: Adam, categorical cross-entropy, batch size 128 (the course lists 32, 64, 128; 128 keeps CPU runs short), up to 50 epochs, `EarlyStopping(monitor="val_loss", patience=5, restore_best_weights=True)` and `ReduceLROnPlateau(factor=0.5, patience=2, min_lr=1e-5)`, the two optional callbacks of the template.

- **MLP (Sobel features), 12 runs:** hidden layers in {[256, 128], [512, 256, 128]} (ReLU, widths shrinking as the template asks) x regularization in {none, dropout 0.3, L2 1e-4} x learning rate in {1e-3, 3e-4}, softmax output of 10 units.
- **MLP (raw pixels):** the best Sobel configuration, once.
- **CNN, 8 runs:** two blocks Conv2D 3 x 3 (ReLU) + MaxPooling 2 x 2 with filters in {(16, 32), (32, 64)}, then Flatten, Dense 128 (ReLU), dropout in {0.25, 0.5}, softmax output; learning rate in {1e-3, 3e-4}.
- **LeNet-5 (course baseline), once:** the course notebook's architecture adapted to 28 x 28 inputs: Conv 6 @ 5 x 5 (tanh), average pooling, Conv 16 @ 5 x 5 (tanh), average pooling, Flatten (256), Dense 120 and 84 (tanh), softmax; Adam 1e-3.
- **Selection:** best validation accuracy per family, ties to the model with fewer parameters; the selected model keeps its early-stopped weights and is scored once on the test set.

**Why:** the course's ranges (§23.3): 16 to 256+ neurons, ReLU and softmax, Adam, learning rate from 1e-4 to 1e-2 (the most critical setting), L2 and dropout as regularization, early stopping. The template asks for 3 x 3 filters, max pooling, dense layers and optional dropout and L2. Measured cost on 54,000 images: about 2 s per epoch for the MLP and 5 s for the CNN, so the 22 runs fit in about 30 minutes of CPU.

**Alternatives rejected:** LeNet-5 as the main CNN (tanh and average pooling are older choices; kept as a course reference); a large random search (1 to 2 hours, harder to explain in 4 pages); retraining the selected models on training + validation (the early-stopping epoch would then have no validation signal).

**Evidence (run R1, 2026-12-14; `report/results/mlp_grid.csv`, `cnn_grid.csv`, `lenet.csv`, figures `mlp_grid.pdf`, `cnn_grid.pdf`):**

- MLP selected: 256-128, dropout 0.3, learning rate 1e-3 (97.13% validation, 235,146 parameters, stopped at epoch 27, best epoch 22). The 12 settings span 96.16% to 97.13%; dropout leads at both depths, the deeper network brings nothing. All four L2 runs hit the 50-epoch cap (best epoch 49 or 50): under this budget the L2 arm is undertrained, so "dropout beats L2" holds for 50 epochs only.
- CNN selected: 32-64, dropout 0.25, learning rate 3e-4 (99.10% validation, 225,034 parameters); 32-64 at 1e-3 reaches 99.08%. The 8 settings span 98.76% to 99.10%; dropout 0.25 beats 0.5 in all four pairs.
- LeNet-5: 98.66% validation, 44,426 parameters.
- One standard error on 6,000 validation images at 97% to 99% accuracy is 0.1 to 0.2 point: rankings inside each grid's top half are not significant (said in the Discussion).

## 5. Evaluation metrics

Accuracy, per-class metrics, confusion matrix, learning curves; why.

**Decision (2026-12-14, by the author):** keep the template's outputs (train and test accuracy, weighted F1, confusion matrix) and add macro-F1, per-digit F1, the training curves (loss and accuracy, train against validation), the number of parameters, the training time per epoch and the prediction time on the 10,000 test images.

**Why:** MNIST classes are balanced (about 10% each), so accuracy, weighted F1 and macro-F1 should agree; per-digit F1 and the confusion matrix show which digits are confused. Training curves show over- or underfitting, and parameters and times give the cost side of the trade-off the course asks to analyse.

**Alternatives rejected:** accuracy alone (hides which digits fail); top-k accuracy (meaningless for 10 balanced classes at 98%+).

**Evidence (run R1; `report/results/comparison.csv`, figures `*_confusion.pdf`, `per_digit_f1.pdf`, `*_curves.pdf`):** test accuracy and macro F1 agree within 0.03 point for every model, as expected with balanced classes; weighted F1 equals accuracy to the third decimal. Per-digit F1 separates the models where accuracy alone would not: the Sobel MLP falls to 95% to 96% on 3, 5, 8 and 9, where the three other models stay at 97.8% or more.

## 6. Results summary

Tables and graphs to put in the report: list them here with the figure file / notebook cell that produces each.

Test set, scored once per model (run R1):

| Model                      | Parameters | Test accuracy | Test macro F1 | Fit-set accuracy |
| -------------------------- | ---------- | ------------- | ------------- | ---------------- |
| MLP, Sobel magnitude       | 235,146    | 96.80%        | 96.77%        | 99.83%           |
| MLP, raw pixels (ablation) | 235,146    | 98.53%        | 98.52%        | 99.92%           |
| CNN 32-64, dropout 0.25    | 225,034    | 99.20%        | 99.19%        | 99.92%           |
| LeNet-5 (course reference) | 44,426     | 98.72%        | 98.71%        | 99.88%           |

Training time per epoch (median of epochs 2+) and prediction time of the 10,000 test images, run R4: MLP Sobel 1.53 s and 0.34 s, MLP pixels 1.48 s and 0.32 s, CNN 5.10 s and 0.77 s, LeNet-5 2.43 s and 0.60 s. A CNN epoch costs about 3.3 times an MLP epoch. Within R4 the same architecture varies by about 20% across settings (256-128: 1.3 to 1.6 s; 32-64 CNN: 5.1 to 6.5 s), so only larger ratios are meaningful. Earlier runs (R1 to R3) are not used for times.

- Table: test comparison above (`comparison.csv`, CNN notebook, last section).
- Figure: `sobel_comparison.pdf` (ANN notebook, "What the template's Sobel loses"): raw digit, template `uint8` Sobel, gradient magnitude.
- Figures: `mlp_grid.pdf`, `cnn_grid.pdf` (validation accuracy per setting).
- Figures: `mlp_curves.pdf`, `cnn_curves.pdf`, `lenet_curves.pdf` (loss and accuracy per epoch).
- Figure: `per_digit_f1.pdf` (four models); confusion matrices `mlp_sobel_confusion.pdf`, `mlp_pixels_confusion.pdf`, `cnn_confusion.pdf`, `lenet5_confusion.pdf`.
- Figures: `mlp_misclassified.pdf`, `cnn_misclassified.pdf`, `cnn_feature_maps.pdf`.

## 7. Discussion

Limitations, sensitivity to hyperparameters, surprises, what we would do next.

- **Engineered edges are a handicap for the MLP (main surprise).** Same network, same split: raw pixels 98.53% test against 96.80% with the Sobel magnitude. The magnitude keeps the outline of a stroke and drops its inside and the edge sign; the dense layers learn better detectors from the pixels. The template's `uint8` Sobel would lose more still (wrap-around noise visible in `sobel_comparison.pdf`).
- **Learned features win.** The CNN halves the error of the best MLP with about the same number of parameters; the first-layer maps look like oriented edge detectors, learned jointly with intensity.
- **Hyperparameter sensitivity is small inside the course's ranges.** About one point of spread for the MLP, 0.3 point for the CNN, close to the validation noise; regularization (dropout) matters more than depth or learning rate, the learning rate mainly changes the number of epochs; the L2 runs all reached the 50-epoch cap, so their rank is a lower bound.
- **Limitations:** one seed and one validation split (no confidence interval per setting); small grids; no data augmentation; timings depend on the CPU; MNIST is nearly solved, so differences between good models are a few dozen test images.
- **Generalization gap.** Every model fits its 54,000 images at 99.8% or more; the gap to the test set is 3.0 points for the edge MLP, 1.4 for the pixel MLP, 0.7 for the CNN (`comparison.csv`, `train_accuracy`).
- **Confusions** (`mlp_sobel_confusion.pdf`, `cnn_confusion.pdf`): edge MLP 320 test errors, mostly 4 read as 9 (21), 5 as 3 (18), 3 and 8 swapped (13 + 13); CNN 80 errors, largest cell 2 read as 7 (9).
- **Mean effect of each value** (means over the other settings, `mlp_grid.csv`, `cnn_grid.csv`): MLP none / dropout / L2 96.35 / 97.03 / 96.72% validation; depth +0.1 point for 2.4 times the parameters; CNN dropout 0.25 / 0.5 99.02 / 98.85%; the learning rate moves accuracy by 0.02 to 0.1 point but the CNN stops after 14.5 epochs at 1e-3 against 27.5 at 3e-4.
- **Where the CNN's parameters sit:** 204,928 of 225,034 (91%) in the dense layer after the flatten; a third convolution block or global average pooling would cut far more than fewer filters.
- **Next:** several seeds per setting, augmentation (small shifts and rotations) for the CNN, batch normalization.

## Run log

One row per experiment worth remembering (including failures). Reference the run id in the sections above.

| Run | Date       | What changed                                                                                                      | Result                                                                                                                                                                                                                                                                            | Notebook cell / figure         |
| --- | ---------- | ----------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------ |
| R1  | 2026-12-14 | Full run of both notebooks, grids of section 4                                                                    | Results of sections 4 to 6; timings unreliable (another job used about 6 cores)                                                                                                                                                                                                   | `executed/`, `report/results/` |
| R2  | 2026-12-15 | Same code rerun for the timings                                                                                   | Same accuracies as R1; times still inconsistent: float64 inputs cast at every batch (pixel models) and the first epoch, which traces the graph, inside the average; another job also started during the run                                                                       | discarded                      |
| R3  | 2026-12-15 | float32 inputs everywhere, per-epoch timer (median of epochs 2+), no other job running (load logged every minute) | Same accuracies as R1 and R2. Times not usable: the laptop slept during the run and the selected MLP measured 3.9 s/epoch, against 1.6 in R2; the same network varies up to 2.5x across R1 to R3. A last timing run (R4) is planned with the laptop plugged in and sleep disabled | `executed/`, `report/results/` |
| R4  | 2026-12-15 | Same code as R3 plus the grid plots' axis limited to the grid range; laptop plugged in, sleep disabled            | Same accuracies as R1 to R3; load logged every minute with no gap (no sleep) and no other job; times above                                                                                                                                                                        | `executed/`, `report/results/` |

## Open questions

- None: the deliverable format was checked on Canvas (2026-12-14).
