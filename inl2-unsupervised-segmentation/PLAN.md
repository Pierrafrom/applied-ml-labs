# INL2 plan

Lightweight plan (see [ADR 0003](../docs/decisions/0003-lightweight-process-for-coursework.md)). Reasoning and decisions live in [`NOTES.md`](NOTES.md); the work happens in `DVA263_INL2_1.ipynb`. Deadline: Monday 2026-12-07, 11:59 (Canvas).

**Problem.** Segment 8,949 credit-card customers on their 6-month usage behaviour, then turn each segment's profile into a product recommendation (saving plan, loan, wealth management...). There is no target: recommendations come from the profiles, not from a label.

**Who writes what.** Decided 2026-12-06: Claude writes the notebook (plumbing and modeling) and drafts the report; the author takes every decision listed below and in `NOTES.md`. The report's AI-use section states it.

## Steps

- [ ] 1. Cleaning and features: drop the row without credit limit, impute `MINIMUM_PAYMENTS`, clip frequencies to 1, drop the redundant `PURCHASES`, add 3 ratios, `log1p` on amounts and counts, standardize
- [ ] 2. Exploration: distributions before and after `log1p`, correlations, PCA explained variance
- [ ] 3. Hierarchical clustering (Ward) on the scaled features: dendrogram, k from 2 to 10, linkage comparison (Ward, average, complete)
- [ ] 4. DBSCAN on the PCA space: number of components, `min_samples`, `eps` from the k-distance plot; hierarchical refitted in the same space for a fair comparison; full-space DBSCAN result kept as a finding (one dense cluster plus noise)
- [ ] 5. Optional reference: k-means on the same features
- [ ] 6. Evaluation: silhouette, Davies-Bouldin, Calinski-Harabasz (DBSCAN on non-noise points, noise share reported), bootstrap stability (adjusted Rand index)
- [ ] 7. Visualization: PCA 2-D and t-SNE (two perplexities) coloured by segment, profile heatmap
- [ ] 8. Segment profiles to recommendations table
- [ ] 9. `NOTES.md` complete, report written (IEEE layout as INL1, 4 pages max) and compiled

## Decisions to respect

- Features: the 16 behavioural variables without `PURCHASES` (= one-off + installments in 99.8% of rows), plus credit utilization (balance / limit), payment ratio (payments / minimum payment) and cash-advance share (cash advance / (cash advance + purchases)). `CUST_ID` never enters a model.
- DBSCAN runs on the first principal components (it finds one dense cluster plus noise on the full scaled space for any `eps`); the hierarchical model is compared in the same space.
- "Train/test" means stability: fit on all customers, then refit on bootstrap subsamples and compare partitions with the adjusted Rand index.
- Grids fixed in `NOTES.md` before running. One `RANDOM_STATE = 42`.

## Definition of done

The notebook runs top to bottom (`nbconvert --execute`), no `TODO` left in `NOTES.md`, `latex/compile.sh inl2` gives 4 pages at most, submission copies in `submission/`.
