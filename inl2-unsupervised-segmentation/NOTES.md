# INL2 decision log

Working log for the INL2 report (max 4 pages). Sections mirror the report outline required by the brief, so the report is assembled from this file. Fill each section **when the decision is made**, not at the end. Method: [`docs/workflow.md`](../docs/workflow.md).

Files cited below under `report/` (figures, `.tex` tables, CSV) are written by the notebook and are git-ignored: running the notebook regenerates them. Of the report only the final PDFs are versioned; its LaTeX source is not.

## 1. Problem formulation

What is predicted/grouped, for whom, with which target/features, and why this question is interesting.

**Decision:** segment the 8,949 active credit-card customers on their 6-month usage behaviour, then map each segment's profile to a product recommendation (saving plan, loan, wealth management, card upgrade...). The imagined user is the bank's marketing team: they need a handful of segments that are distinct, stable and explainable in one sentence. No target: recommendations come from segment profiles, written as rules over the features (for example high utilization and minimum-only payments lead to a consolidation loan offer).

**Why:** the brief asks for recommendations on target customer groups with clustering; a segmentation that cannot be explained to marketing gives no recommendation, so interpretability is a selection criterion next to the internal metrics.

**Alternatives rejected:** predicting a product directly (no label exists); one segment per product decided in advance (the data would only confirm a prior).

**Evidence:** brief (`README.md`); data exploration on 2026-12-06: 8,950 rows, 17 numeric variables plus `CUST_ID`.

## 2. Preprocessing and sampling

Missing values, scaling, outliers, sampling/splitting (clustering has no labels: say what train/test means here, if anything).

**Decision:**

- Drop `CUST_ID` (identifier) and the single row without `CREDIT_LIMIT`.
- Impute the 313 missing `MINIMUM_PAYMENTS` with the median (77% of them have `PAYMENTS` = 0).
- Clip `CASH_ADVANCE_FREQUENCY` to 1 (8 rows above 1, impossible for a frequency).
- Drop `PURCHASES`, equal to one-off plus installment purchases in 99.8% of rows (exact redundancy).
- Add 3 ratios that map to recommendations: credit utilization (balance / credit limit), payment ratio (payments / minimum payment) and cash-advance share (cash advance / (cash advance + purchases), 0 for the single customer with neither). 227 customers are above their limit (utilization up to 15.9): kept, as over-limit is a real risk signal, and tamed by `log1p` like the other skewed variables (decided 2026-12-06).
- Apply `log1p` to amounts, counts, the payment ratio and utilization (skewness up to 13.6, 23% to 66% zeros), keep frequencies in [0, 1] as they are, then standardize everything (19 features). Course §12: heavy tails are reduced first, and standardization is preferred when there are many outliers.
- **Sampling:** there is no label, so there is no train/test split for fitting. Every model is fitted on all customers, and "test" means stability: each model is refitted on 20 bootstrap subsamples of 80% of the customers, and the subsample partition is compared with the full one by the adjusted Rand index on the shared customers.

**Why:** distance-based clustering on raw amounts is dominated by a few extreme customers, and redundant columns double-count one behaviour. Stability answers the real question behind a test set here: would the same segments appear on other customers of the same bank?

**Alternatives rejected:** dropping the 313 rows (3.5% of customers, biased towards non-payers); a hold-out assignment (it only checks the assignment rule, not whether the segments exist); no transformation (distances dominated by outliers).

**Evidence:** exploration of 2026-12-06 (skewness and zero shares per column, `PURCHASES` identity, `CASH_ADVANCE_FREQUENCY` maximum 1.5).

## 3. Hyperparameters (per algorithm)

Hierarchical (linkage, metric, cut), DBSCAN (eps, min_samples, how chosen, e.g. k-distance plot), optional k-means (k).

**Decision:** grids fixed before running (2026-12-06).

- **Hierarchical (agglomerative), full scaled space:** Ward linkage, Euclidean distance, number of clusters k from 2 to 10. Linkage comparison at the chosen k: Ward, average, complete and single, the criteria of the course notebook (course §19.2.1 and §19.3).
- **DBSCAN, PCA space:**
  - number of principal components in {2, 3, 5}, 5 being the course's average-eigenvalue rule (§18.5: 5 eigenvalues above the mean of 1, 78% of the variance);
  - `min_samples` in {10, 20, 40};
  - `eps` at the 90th, 95th and 98th percentiles of the k-distance curve (k = `min_samples`) of that space.
  - That makes 27 combinations.
- **Hierarchical, same PCA spaces:** Ward, k from 2 to 10, for a fair comparison with DBSCAN.
- **k-means (optional reference):** k from 2 to 10, `n_init` = 10, on the full scaled space.

**Why:**

- Ward minimizes within-cluster variance and gives compact, balanced segments. Average and complete linkage are known to isolate outliers into tiny clusters on skewed data; the comparison will show it.
- On the full space DBSCAN finds one dense cluster plus noise for any `eps`: 16+ dimensions spread the density evenly. A few principal components keep most of the structure (2 components: 54% of the variance, 5 components: 79%).
- `eps` is read from the k-distance plot, the standard heuristic, at fixed percentiles so that the choice is reproducible.

**Grid revision (R2, 2026-12-06, decided by the author):** none of the 27 planned DBSCAN settings passed the selection rule of section 4: every setting gives one dominant cluster (8,400 to 8,900 customers) plus micro-clusters of 6 to 31 customers. Smaller `eps` values split the dense core, so the `eps` percentiles are extended to {0.5, 0.6, 0.7, 0.8, 0.9, 0.95, 0.98} (63 settings), clusters below 2% of the customers are counted as noise, and the noise cap is raised from 10% to 25%. Two settings then pass:

- 2 components, `min_samples` = 10, 70th percentile: 2 segments (4,898 and 2,042), 22.4% noise, silhouette 0.518;
- 5 components, `min_samples` = 10, 70th percentile: 3 segments (4,213, 2,629, 377), 19.3% noise, silhouette 0.245.

Chosen: the 5-component setting, the course's average-eigenvalue space (78% of the variance). Silhouettes from 2-D and 5-D spaces are not comparable, because fewer dimensions inflate them.

**Alternatives rejected:** DBSCAN on t-SNE coordinates (t-SNE distorts distances and densities, so it is used for visualization only); HDBSCAN (not required, and the brief asks for DBSCAN).

**Evidence:** feasibility test of 2026-12-06: Ward with k = 4 runs in 2 s on all customers (silhouette 0.17); full-space DBSCAN with `min_samples` = 32 gives 1 cluster plus 65 to 714 noise points for `eps` between 2.1 and 3.0.

## 4. Model selection method

How the number of clusters / parameters is chosen and why.

**Decision:**

- **Hierarchical and k-means:** k is chosen by combining the dendrogram, the internal metrics over k = 2 to 10 (silhouette, Davies-Bouldin, Calinski-Harabasz), bootstrap stability and interpretability. We look for the smallest k where the metrics stop improving clearly, the stability stays above 0.8 ARI and every segment can be described in one sentence.
- **DBSCAN:** keep the combinations with at least 2 clusters, at most 10% noise and no cluster below 2% of the customers. Among those, take the best silhouette on non-noise points.

**Why:** internal metrics alone favour k = 2 on overlapping data; a marketing team needs a handful of segments. Stability guards against segments that exist only in this sample.

**Alternatives rejected:** a single metric (each one has a known bias: Calinski-Harabasz grows with compact balanced clusters, silhouette favours few clusters); the gap statistic (costly, little gain for 4 pages).

**Choice (R1, 2026-12-06, decided by the author on segment profiles):** Ward with k = 6. The metrics do not agree: silhouette is best at k = 2 (0.200) and flat around 0.15 from k = 3 to 10; Davies-Bouldin is lowest at k = 8 to 10; stability is low everywhere (adjusted Rand 0.39 to 0.60) and rises slowly with k. The profiles decided: at k = 6 every segment is distinct and nameable (installment shoppers, new customers, inactive, cash-advance borrowers, heavy indebted users, affluent transactors). k = 5 merges inactive customers and installment shoppers; k = 4 also loses new customers and heavy indebted users.

**Evidence (R1):**

- Ward, full space: silhouette 0.148 to 0.200, stability 0.39 to 0.60 for k = 2 to 10.
- k-means reference: silhouette 0.17 to 0.25, stability 0.73 to 0.99. Ward's greedy merges make it far less stable than k-means on the same features.
- Linkages at k = 3 to 6: average and single isolate outliers (one cluster of 8,691 to 8,947 customers plus singletons, the chaining effect); complete keeps a cluster of 8,134 customers up to k = 4; only Ward gives balanced segments.

## 5. Evaluation metrics

Internal metrics (silhouette, Davies-Bouldin, Calinski-Harabasz...), stability, interpretability; PCA / t-SNE for visualization.

**Decision:**

- The course's list for unsupervised problems (§13.1): silhouette, Dunn index, contingency matrix, stability measures.
- **Silhouette:** cohesion against separation, in [−1, 1].
- **Dunn index:** smallest distance between two clusters divided by the largest cluster diameter; higher is better (computed per cluster pair, no full distance matrix).
- **Contingency matrix:** hierarchical against DBSCAN partitions, to show where the two models agree.
- **Davies-Bouldin:** average similarity between each cluster and its closest one; lower is better.
- **Calinski-Harabasz:** ratio of between-cluster to within-cluster dispersion; higher is better.
- **Bootstrap stability:** mean adjusted Rand index over the 20 subsamples.
- **DBSCAN:** the metrics are computed on non-noise points, and the noise share is reported next to them.
- **Visualization:** PCA in 2-D and t-SNE (perplexity 30 and 50) coloured by segment.
- **Interpretability:** a profile heatmap of the segment medians in z-scores.

**Why:** with no ground truth, each internal metric gives one view of the geometry, and stability gives the reproducibility. PCA preserves global distances and t-SNE local neighbourhoods, so they show complementary views.

**Alternatives rejected:** external metrics (no labels); t-SNE as a metric (its clusters are partly an artifact of perplexity).

**Evidence (R3, notebook section 6, `report/model_comparison.tex`):**

| Model           | Segments | Noise | Silhouette (full / 5 PCs) | Davies-Bouldin | Calinski-Harabasz | Dunn  | Stability (ARI) |
| --------------- | -------- | ----- | ------------------------- | -------------- | ----------------- | ----- | --------------- |
| Ward (k = 6)    | 6        | 0%    | 0.153 / 0.185             | 1.876          | 1,389             | 0.041 | 0.552 ± 0.048   |
| k-means (k = 6) | 6        | 0%    | 0.209 / 0.275             | 1.566          | 1,875             | 0.022 | 0.986 ± 0.005   |
| DBSCAN (5 PCs)  | 3        | 19.3% | 0.193 / 0.245             | 1.333          | 2,037             | 0.073 | 0.912 ± 0.020   |

- The DBSCAN metrics are computed on the 81% of customers it keeps, which flatters them.
- Ward and k-means agree at an adjusted Rand index of 0.51.
- Linkages at k = 6: Ward sizes 701 to 2,295; complete 1 to 3,034; average 8,691 plus 5 small clusters; single 8,941 plus singletons.
- Average and single linkage get good Davies-Bouldin and Dunn values only by isolating a handful of points.

## 6. Cluster profiles and recommendations

**Decision (validated by the author, 2026-12-06):** the recommendations rest on Ward's 6 segments. DBSCAN's stable cores serve as a check. Segment names and products, with the raw medians that justify them:

| Segment                | Customers | Distinctive profile (median)                           | Recommendation                               |
| ---------------------- | --------- | ------------------------------------------------------ | -------------------------------------------- |
| Affluent transactors   | 1,531     | purchases 2,161 $, limit 6,000 $, utilization 12%      | premium rewards card and wealth management   |
| Cash-advance borrowers | 2,295     | cash advance 1,188 $, purchases 0, utilization 65%     | personal loan replacing costly cash advances |
| Heavy indebted users   | 1,096     | balance 2,055 $, cash advance 1,312 $, utilization 60% | debt-consolidation loan and budgeting advice |
| Inactive               | 1,295     | balance 27 $, purchases 181 $                          | reactivation and a starter saving plan       |
| Installment shoppers   | 2,031     | installments, no cash advance, utilization 16%         | installment financing at a preferential rate |
| New customers          | 701       | tenure 7 months, limit 1,500 $                         | onboarding and a regular saving plan         |

**Why:** each product answers the segment's distinctive behaviour. Ward is the brief's hierarchical model and gives the most readable segments. Its instability (adjusted Rand 0.55) is mitigated by DBSCAN: its cores confirm the two largest segments (2,102 of the 2,295 cash-advance borrowers in core 1, 1,938 of the 2,031 installment shoppers in core 0). Its noise gathers the in-between customers (60% of new customers, 47% of heavy indebted users), who should be targeted with caution.

**Alternatives rejected:** recommending only for DBSCAN's 3 cores (too coarse, 19% of customers left out); k-means segments (most stable, but the brief asks for hierarchical clustering and DBSCAN).

**Evidence:** notebook sections 4, 5 and 8; `report/figures/profiles.pdf`, `report/recommendations.tex`.

## 7. Results summary

Tables and graphs for the report:

- Model comparison table: `report/model_comparison.tex`.
- Choice of k: `figures/k_selection.pdf` (silhouette, Davies-Bouldin, stability for Ward and k-means).
- `figures/dendrogram.pdf`: the largest gap separates 2 groups, consistent with the silhouette.
- `figures/profiles.pdf`: segment heatmap.
- `figures/k_distance.pdf`: chosen eps.
- `figures/pca_scatter.pdf`, `figures/tsne.pdf`.
- Recommendations: `report/recommendations.tex`.
- Also available: `figures/pca_scree.pdf`, `figures/log_transform.pdf`.

## 8. Discussion

- **No clear cluster structure:** all silhouettes stay below 0.3. The customers form a continuum of behaviours with a few dense cores, so segments are a useful simplification, not natural groups.
- **DBSCAN and dimension:** in 19 dimensions DBSCAN gives one blob (course §19.1.5). In 5 principal components it only segments when it accepts 19% noise. The pre-fixed grid (27 settings) had to be revised (R2), and that revision is a limitation: the noise cap was raised after seeing the results.
- **Readability against stability:** Ward gives the most readable segments but the least stable ones (adjusted Rand 0.55). k-means is stable (0.99) on the same features, so the instability comes from Ward's greedy, irreversible merges. DBSCAN is stable but coarse.
- **Linkage matters:** average and single linkage isolate outliers. Their good Davies-Bouldin and Dunn values are artifacts, which shows that a single metric can mislead.
- **Hyperparameter sensitivity:**
  - DBSCAN is very sensitive to `eps`: between the 70th and 80th percentile it goes from 3 segments to 1;
  - Ward's k changes the story more than the metrics do (k = 5 merges inactive customers with installment shoppers).
- **Limits of the recommendations:** they are rules from profiles, not tested on outcomes. Imputed minimum payments (3.5%) and the 227 over-limit customers may shift some segment boundaries.
- **Next steps:** an A/B test of the offers per segment; HDBSCAN, which handles varying densities; consensus clustering across Ward, k-means and DBSCAN (course §15.6, ensembles of clusterings).

## Run log

One row per experiment worth remembering (including failures). Reference the run id in the sections above.

| Run | Date       | What changed                                                                               | Result                                                                          | Notebook cell / figure                         |
| --- | ---------- | ------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------- | ---------------------------------------------- |
| R1  | 2026-12-06 | Exploration: Ward and k-means k = 2..10, 27 DBSCAN settings, linkages                      | Ward unstable (0.39 to 0.60), no DBSCAN setting valid, average and single chain | scratch script, then notebook sections 4 and 5 |
| R2  | 2026-12-06 | DBSCAN grid revised: eps percentiles from 0.5, clusters below 2% as noise, noise up to 25% | 2 valid settings, 5-PC setting chosen (3 segments, 19.3% noise)                 | notebook section 5                             |
| R3  | 2026-12-06 | Full notebook run with Ward k = 6, DBSCAN 5 PCs, k-means reference, t-SNE                  | Stability Ward 0.55, k-means 0.99, DBSCAN 0.91                                  | sections 6 to 8                                |

## Open questions

- None left for INL2.
