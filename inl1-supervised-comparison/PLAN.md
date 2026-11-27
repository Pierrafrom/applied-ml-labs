# INL1 plan

Lightweight plan (see [ADR 0003](../docs/decisions/0003-lightweight-process-for-coursework.md)). Reasoning and decisions live in [`NOTES.md`](NOTES.md); the work happens in [`DVA263_INL1_1.ipynb`](DVA263_INL1_1.ipynb).

**Problem.** Predict the set of preferred positions (14 outfield labels, multi-label) of a FIFA 18 player from his 29 outfield attributes, then use the errors for a versatility score and a list of misplaced players.

**Who writes what.** Plumbing is tested in `src/applied_ml/inl1/`: loader (dedup, GK exclusion, modifier parsing, multi-hot labels) and `label_scores`. The notebook holds the machine learning (split, pipelines, thresholds, grids, CV, metrics, figures, analysis); it was completed by Claude on request on 2026-11-23, and the reasoning stays in `NOTES.md` for review.

## Steps

- [ ] 1. Problem formulation and exploration (label frequencies, co-occurrence)
- [ ] 2. Iterative stratified 80/20 split, sanity check of test label counts
- [ ] 3. Pipelines: NB, RF, SVM (One-vs-Rest), RF native, k-NN, frequency baseline
- [ ] 4. Per-label threshold tuning from out-of-fold scores
- [ ] 5. Grids fixed in `NOTES.md`, then 5-fold CV model selection
- [ ] 6. Final test evaluation, once per model
- [ ] 7. Figures and tables saved to `report/figures/`
- [ ] 8. Versatility score and misplaced-players analysis with validation
- [ ] 9. Discussion, `NOTES.md` complete, report written and compiled (4 pages max)

## Decisions to respect

- Features are the 29 outfield attributes (the 5 goalkeeper attributes are dropped, `NOTES.md` Decision 6). Overall, Potential, Value, Wage, Club, Nationality, Age and per-position ratings never enter the model (ratings are used only to validate step 8).
- Grids: at most 30 combinations per algorithm, at most 12 for the SVM; fixed in `NOTES.md` before running.
- Selection score: mean CV macro-F1 of out-of-fold predictions at the tuned thresholds.
- SVM scores are `decision_function` values, thresholded on their own scale.
- No class weights, no resampling: thresholds are the only imbalance remedy.
- Misplaced player: unlisted position whose score reaches that position's threshold. Validation: share of flagged pairs whose EA rating at the suggested position is at least the player's lowest listed-position rating, compared with an equally sized random control of unlisted, unflagged pairs.

## Definition of done

`uv run pytest`, the notebook runs top to bottom (`nbconvert --execute`), no `TODO` left in `NOTES.md`, `latex/compile.sh inl1` succeeds.
