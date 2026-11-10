# INL2 decision log

Working log for the INL2 report (max 4 pages). Sections mirror the report outline required by the brief, so the report is assembled from this file. Fill each section **when the decision is made**, not at the end. Method: [`docs/workflow.md`](../docs/workflow.md).

## 1. Problem formulation

What is predicted/grouped, for whom, with which target/features, and why this question is interesting.

**Decision:** <!-- TODO -->

**Why:** <!-- TODO: the reasoning, with numbers when they exist -->

**Alternatives rejected:** <!-- TODO -->

**Evidence:** <!-- TODO: notebook cell / figure / run id -->

## 2. Preprocessing and sampling

Missing values, scaling, outliers, sampling/splitting (clustering has no labels: say what train/test means here, if anything).

**Decision:** <!-- TODO -->

**Why:** <!-- TODO: the reasoning, with numbers when they exist -->

**Alternatives rejected:** <!-- TODO -->

**Evidence:** <!-- TODO: notebook cell / figure / run id -->

## 3. Hyperparameters (per algorithm)

Hierarchical (linkage, metric, cut), DBSCAN (eps, min_samples, how chosen, e.g. k-distance plot), optional k-means (k).

**Decision:** <!-- TODO -->

**Why:** <!-- TODO: the reasoning, with numbers when they exist -->

**Alternatives rejected:** <!-- TODO -->

**Evidence:** <!-- TODO: notebook cell / figure / run id -->

## 4. Model selection method

How the number of clusters / parameters is chosen and why.

**Decision:** <!-- TODO -->

**Why:** <!-- TODO: the reasoning, with numbers when they exist -->

**Alternatives rejected:** <!-- TODO -->

**Evidence:** <!-- TODO: notebook cell / figure / run id -->

## 5. Evaluation metrics

Internal metrics (silhouette, Davies-Bouldin, Calinski-Harabasz...), stability, interpretability; PCA / t-SNE for visualization.

**Decision:** <!-- TODO -->

**Why:** <!-- TODO: the reasoning, with numbers when they exist -->

**Alternatives rejected:** <!-- TODO -->

**Evidence:** <!-- TODO: notebook cell / figure / run id -->

## 6. Cluster profiles and recommendations

Per-cluster profile and the matching recommendation (saving plan, loan, wealth management...).

**Decision:** <!-- TODO -->

**Why:** <!-- TODO: the reasoning, with numbers when they exist -->

**Alternatives rejected:** <!-- TODO -->

**Evidence:** <!-- TODO: notebook cell / figure / run id -->

## 7. Results summary

Tables and graphs to put in the report: list them here with the figure file / notebook cell that produces each.

- <!-- TODO -->

## 8. Discussion

Limitations, sensitivity to hyperparameters, surprises, what we would do next.

- <!-- TODO -->

## Run log

One row per experiment worth remembering (including failures). Reference the run id in the sections above.

| Run | Date          | What changed | Result | Notebook cell / figure |
| --- | ------------- | ------------ | ------ | ---------------------- |
| R1  | <!-- TODO --> |              |        |                        |

## Open questions

- <!-- TODO -->
