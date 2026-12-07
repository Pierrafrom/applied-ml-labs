# INL3 decision log

Working log for the INL3 report (max 4 pages). Sections mirror the report outline required by the brief, so the report is assembled from this file. Fill each section **when the decision is made**, not at the end. Method: [`docs/workflow.md`](../docs/workflow.md).

Files cited below under `report/` (figures, `.tex` tables, CSV) are written by the notebook and are git-ignored: running the notebook regenerates them. Of the report only the final PDFs are versioned; its LaTeX source is not.

## 1. Problem formulation

What is predicted/grouped, for whom, with which target/features, and why this question is interesting.

**Decision:** <!-- TODO -->

**Why:** <!-- TODO: the reasoning, with numbers when they exist -->

**Alternatives rejected:** <!-- TODO -->

**Evidence:** <!-- TODO: notebook cell / figure / run id -->

## 2. Sampling of training and test sets

Use of the 60,000 / 10,000 split, validation split carved from training, seed.

**Decision:** <!-- TODO -->

**Why:** <!-- TODO: the reasoning, with numbers when they exist -->

**Alternatives rejected:** <!-- TODO -->

**Evidence:** <!-- TODO: notebook cell / figure / run id -->

## 3. Feature transformation

Normalization, flattening vs 2D input, any extraction/augmentation, and why per model family.

**Decision:** <!-- TODO -->

**Why:** <!-- TODO: the reasoning, with numbers when they exist -->

**Alternatives rejected:** <!-- TODO -->

**Evidence:** <!-- TODO: notebook cell / figure / run id -->

**Observation (setup, 2026-12-07), to decide before implementing:** the template's `extract_edge_features` applies `scipy.ndimage.sobel` on `uint8` images, whose output is `uint8` too. On 2,000 training images, 15% of the pixels have a negative Sobel response, which the unsigned type cannot hold, and 23% of the pixels differ from the clipped float computation. Options: keep the template as is (the instructor's pipeline), convert to float before Sobel, or use the gradient magnitude of both axes.

## 4. Architectures and hyperparameters

Neural network and CNN: layers, units/filters, activations, optimizer, learning rate, batch size, epochs, regularization; how and why chosen.

**Decision:** <!-- TODO -->

**Why:** <!-- TODO: the reasoning, with numbers when they exist -->

**Alternatives rejected:** <!-- TODO -->

**Evidence:** <!-- TODO: notebook cell / figure / run id -->

## 5. Evaluation metrics

Accuracy, per-class metrics, confusion matrix, learning curves; why.

**Decision:** <!-- TODO -->

**Why:** <!-- TODO: the reasoning, with numbers when they exist -->

**Alternatives rejected:** <!-- TODO -->

**Evidence:** <!-- TODO: notebook cell / figure / run id -->

## 6. Results summary

Tables and graphs to put in the report: list them here with the figure file / notebook cell that produces each.

- <!-- TODO -->

## 7. Discussion

Limitations, sensitivity to hyperparameters, surprises, what we would do next.

- <!-- TODO -->

## Run log

One row per experiment worth remembering (including failures). Reference the run id in the sections above.

| Run | Date          | What changed | Result | Notebook cell / figure |
| --- | ------------- | ------------ | ------ | ---------------------- |
| R1  | <!-- TODO --> |              |        |                        |

## Open questions

- <!-- TODO -->
