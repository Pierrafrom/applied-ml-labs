# INL1 decision log

Working log for the INL1 report (max 4 pages). Sections mirror the report outline required by the brief, so the report is assembled from this file. Fill each section **when the decision is made**, not at the end. The notebook's questions point here: write the reasoning in this file; the notebook keeps only short conclusions. Method: [`docs/workflow.md`](../docs/workflow.md). Steps: [`PLAN.md`](PLAN.md).

Files cited below under `report/` (figures, `.tex` tables, CSV) are written by the notebook and are git-ignored: running the notebook regenerates them. Of the report only the final PDFs are versioned; its LaTeX source is not.

## 1. Problem formulation

**Formulation.** Given the 29 outfield playing attributes (scale 1 to 99) of an outfield FIFA 18 player, predict the **set of positions** EA lists for him, among 14 positions (CAM, CB, CDM, CF, CM, LB, LM, LW, LWB, RB, RM, RW, RWB, ST). This is multi-label classification: one sample is one player, one label is one position (1 if listed, 0 otherwise), and the model outputs one score per position, turned into yes/no by a per-position threshold (section 4). Equivalently, a function from 29 numbers to a vector of 14 zeros and ones.

**Decision 1, why a set and not one position:** 51.6% of the 15,905 outfield players list two positions or more (7,692 list one, 5,880 two, 1,992 three, 341 four). A single-label formulation would throw this away. The positions also have structure a single label cannot express: 73% of LWB also list LB, 71% of RWB list RB, 63% of CDM list CM, 49% of CF list ST.

**Decision 2, the set is unordered:** the listed order is not a reliable "main position". The first listed position has the best EA rating among the listed ones in only 45% of cases, the list is sorted by decreasing rating in only 40% of cases, and both orders exist for the same pair (CM CDM 675 players, CDM CM 580; RM LM 343, LM RM 336). The field is a plain string such as `ST LW`, with no weight or percentage.
*Rejected:* an ordered formulation (main position, then secondary ones): it relies on an order that carries almost no information and doubles the work (two predictions), which a 4-page report cannot hold.

**Decision 3, the target is EA's annotation, not measured ability:** the listed positions are written by the game's creators; nothing is measured on a pitch. We predict what EA wrote. When the model disagrees, we call it a suggestion to check, never an error of EA. Two facts support this caution: the best-rated position is among the listed ones in only 55% of cases, and the per-position ratings are a formula of the attributes (linear regression R2 = 0.999), so they only give a consistency check against EA's own weighting (section 6), not independent proof.
*Rejected:* presenting the labels as a noisy measure of true versatility: it cannot be verified with this data and would overstate what we know.

**Decision 4, the imagined user is a recruiter:** someone looking for players able to fill several roles. Missing a versatile player (false negative) costs more than one extra player to check (false positive). This gives a concrete meaning to the versatility score and to the misplaced-players list. We still tune each threshold to maximize F1 (equal costs), because we have no real cost figures; the recall versus precision trade-off is discussed in section 8.
*Rejected:* a coach composing a team (a false positive is the costly one, which would require stricter thresholds and change the plan); a purely descriptive study (honest but says nothing about use).

**Decision 5, scope of data:** goalkeepers (2,024 players) are excluded because they always have the single label GK and are trivially separable; including them would inflate the metrics without anything learned. Features are the playing attributes only, minus the 5 goalkeeper attributes (34 to 29, see Decision 6). Overall, Potential, Value, Wage, Club, Nationality and Age are not playing attributes, and the per-position ratings are derived from the attributes and tied to the position itself, so they are used for validation only, never as features.

**Decision 6, drop the 5 goalkeeper attributes (34 to 29 features):** among outfield players they are squeezed around a mean of 10.6 (std about 3, versus 9 to 19.5 for the other attributes) and do not separate positions (AUC about 0.5). They carry no signal and add noise and redundancy that hurt Naive Bayes in particular. Dropped in the notebook right after the exploration (2c), so the loader stays generic.
*Rejected:* keeping all 34 and letting the models ignore them (no benefit, and Naive Bayes cannot ignore a feature); deciding by CV (an experiment for five near-constant columns is not worth its cost).

**Alternatives rejected for the problem itself:** single-label position (the obvious first idea, too simple); wage or value tier "moneyball" (market-driven target, noisy); growth potential of young players (EA estimate, and 75% of players aged 21 or less have Potential minus Overall of at least 10, so a naive threshold is unusable).

**Data cleaning:** keep the first row of each duplicated `ID` (52 duplicates, 17,981 rows to 17,929). 2,821 attribute cells such as `81+1` or `66-5` (659 players, 3.7%, 67% positive deltas, median 2 points, maximum 39) hold a base value followed by a signed delta that the dataset does not document. Only the base value is kept; the alternative, summing the delta, was not chosen. **Why base:** the delta is undocumented, so the base value is the only one whose meaning is certain (summing would assume the delta is a bonus to apply). *Planned check:* rerun the selection with the summed parsing and compare **cross-validation** macro-F1 on the training set, never the test set (choosing a parsing on the test set would leak); report the gap in the discussion.

**Evidence:** `tests/inl1/test_data.py`; loader output on the real data: 15,905 players x 34 features, 14 labels; order and rating checks run on 8,213 multi-position outfield players.

**Exploration findings (notebook 2a to 2c, figures `report/figures/co_occurrence.pdf`):** rare positions are RW and LW (about 800 players), CF (349), RWB and LWB (about 190); label co-occurrence is asymmetric and nested (73% of LWB list LB, only 7% of LB list LWB), with three families (defence, midfield, attack) and CB never co-occurring with attackers. So One-vs-Rest ignores label structure that a native multi-label model (RF, k-NN) can use; to be measured, not assumed. All attributes share the 1 to 99 scale but their spread differs (std 3 for GK attributes up to 19.5 for Marking and tackles); SVM and k-NN need scaling, RF and Gaussian NB do not change with it, and a `StandardScaler` stays in every pipeline for uniformity. 15 of 34 attributes correlate above 0.8 with another one (hurts Naive Bayes).

## 2. Sampling of training and test sets

**Decision:** 80/20 hold-out with iterative stratification (`iterative-stratification`, `MultilabelStratifiedShuffleSplit`), seed 42; the test set is scored once per final model.

**Why:** rare positions (CF 349, LWB 188, RWB 189 players) could be almost absent from a random test set, which would make their F1 unstable or undefined. scikit-learn cannot stratify multi-label data; iterative stratification balances each label separately, starting with the rarest.

**Alternatives rejected:** stratifying on the exact label combination with rare combinations merged (sklearn-native but approximate for rare labels); plain random split.

**Evidence:** smoke test on the real labels: 12,735 train / 3,170 test, at least 38 test examples per label (minimum 30 required). Full run (R1, notebook section 3): train and test label proportions differ by at most 0.1 point for every position; the tightest labels are LWB and RWB (1.18% train, 1.20% test, 38 test players each).

## 3. Hyperparameters (per algorithm)

**Decision:** Gaussian NB, Random Forest and SVM (RBF kernel) trained One-vs-Rest, plus RF native multi-label, k-NN and a label-frequency baseline. Grids, fixed before running (at most 30 combinations per algorithm, at most 12 for the SVM):

- **Gaussian NB:** `var_smoothing` in {1e-9, 1e-8, ..., 1e-1} (9 values, log scale). Its only knob: it adds a share of the largest variance to every variance, which only matters when an attribute has a tiny variance within a class. Expected to be flat.
- **Random Forest, One-vs-Rest and native (same grid, so the comparison is fair):** `max_features` in {sqrt (about 5 of 29), 0.4, 0.7} x `min_samples_leaf` in {1, 3, 10, 30} = 12. `max_features` trades decorrelation of the trees against their individual strength; `min_samples_leaf` controls overfitting and smooths the leaf probabilities that the thresholds are tuned on. `n_estimators` is fixed at 300, not tuned: more trees only reduce variance until a plateau, never hurt accuracy, and 300 is a reasonable cost (bench: about 10 s per One-vs-Rest fit on a fold).
- **SVM (RBF):** `C` in {0.3, 1, 3, 10} x `gamma` in {0.01, 0.03, 0.1} = 12 in R1; its optimum sat on two edges (C=0.3, gamma=0.1), so R4 shifts the grid to `C` in {0.1, 0.3, 1, 3} x `gamma` in {0.03, 0.1, 0.3} = 12 (C=10 dropped: it overfit). The gamma range is centered on scikit-learn's `"scale"` value, 1 / (29 standardized features) = 0.034, one decade around it. C above 10 slows the fit sharply (more support vectors) for a marginal expected gain.
- **k-NN:** `n_neighbors` in {15, 25, 50, 75} x `weights` in {uniform, distance} = 8 in R1; its optimum sat on the edge (k=75), so R4 uses {25, 50, 75, 100, 150, 200} x 2 = 12. A small k gives coarse probabilities (k + 1 distinct values), which makes per-label thresholds coarse; larger k smooths them at the cost of blurring rare positions.
- **Baseline:** no grid.

**Why:** One-vs-Rest gives the same decomposition to the three required algorithms, so the comparison is fair; RF native shows what a model gains from seeing the label structure; the baseline anchors every comparison. No class weights or resampling: threshold tuning is the only imbalance remedy, which keeps the grids small.

**Alternatives rejected:** Classifier Chain and Decision Tree (optional, no room in 4 pages); class weights and SMOTE.

**Evidence (R1, notebook section 6, `report/figures/hyperparameters.pdf`, `report/best_parameters.tex`):** best CV macro-F1 per algorithm (mean +/- std over 5 folds):

| Model             | Best parameters                        | CV macro-F1     |
| ----------------- | -------------------------------------- | --------------- |
| RF native         | max_features=sqrt, min_samples_leaf=3  | 0.527 +/- 0.010 |
| RF One-vs-Rest    | max_features=sqrt, min_samples_leaf=3  | 0.522 +/- 0.009 |
| k-NN              | n_neighbors=150, weights=distance (R4) | 0.513 +/- 0.011 |
| SVM One-vs-Rest   | C=0.3, gamma=0.1 (R1 and R4)           | 0.504 +/- 0.007 |
| Gaussian NB       | var_smoothing=0.01                     | 0.434 +/- 0.007 |
| Baseline (priors) | none                                   | 0.207 +/- 0.001 |

Sensitivity: Naive Bayes is flat over 8 decades of `var_smoothing` (0.434 everywhere), as expected. Both forests are flat too (0.51 to 0.53 over the whole grid), optimum inside the grid (leaf 3, sqrt); larger leaves lose about 0.01. In R1 the SVM optimum sat on two edges (smallest C, largest gamma) and the k-NN optimum on the largest k (75). R4 extended both grids: the SVM keeps C=0.3, gamma=0.1, now inside the grid (smaller C or larger gamma lose up to 0.01; C=3 with gamma=0.3 overfits at 0.48), and k-NN plateaus from k=75 on (0.512 to 0.513, best k=150). The extension gains nothing measurable. Runtime of the grid (R4): RF One-vs-Rest 14 min, SVM 11 min, RF native 4 min.

## 4. Model selection method

**Decision:** 5-fold CV on the training set (iterative-stratified folds, same folds for every model). Selection score: mean CV macro-F1 of out-of-fold predictions at the per-label thresholds below (highest mean wins; no tie-breaking rule). One decision threshold per position, chosen from out-of-fold scores on the training set to maximize that position's F1, never from the test set. SVM scores are `decision_function` values thresholded on their own scale (no calibration); the baseline scores each label with its training prior.

**Why:** hold-out plus CV keeps the test set untouched while giving mean and spread for comparison, at an affordable cost on 12.7k rows. The default threshold of 0.5 penalizes rare positions.

**Alternatives rejected:** nested CV (too heavy for a One-vs-Rest SVM on 14 labels); repeated CV without a hold-out (no independent final test); fixed 0.5 threshold; one global threshold.

**Evidence (R1):** test macro-F1 is within 0.007 of the CV estimate for every model (RF native 0.527 CV, 0.520 test), so selecting on CV did not overfit. The F1-optimal thresholds favor recall: the best model predicts 2.21 positions per test player against 1.69 listed (section 6).

## 5. Evaluation metrics

**Decision:** macro-F1 (primary), micro-F1, samples-F1, Hamming loss, subset accuracy, and per-position F1.

**Why:** macro-F1 gives every position the same weight, which matters because the labels are imbalanced; micro-F1 is dominated by frequent positions; samples-F1 measures quality per player; Hamming loss and subset accuracy are the standard multi-label error views, the latter very strict.

**Alternatives rejected:** micro-F1 as the primary metric (hides rare positions).

**Evidence (R1, `report/model_comparison.tex`):** the metrics agree on the large gaps (NB well below the four others, everything far above the baseline) but not on the order of the four best models: macro-F1 puts the two forests first (0.520), micro-F1 puts RF One-vs-Rest first (0.645) with SVM and RF native at 0.642, subset accuracy puts RF One-vs-Rest first (0.347). A paired bootstrap on the test set (R4, 1,000 resamples) settles the order: the two forests are tied (gap [−0.008, 0.009]), SVM ([+0.006, +0.028]) and k-NN ([+0.005, +0.021]) are slightly but significantly below RF native, Naive Bayes far below ([+0.078, +0.103]). The baseline's tuned thresholds predict every position (constant scores), hence F1 = 2p/(1+p) per label and subset accuracy 0.

## 6. Versatility and misplaced players

**Decision:** versatility score = number of positions predicted for a test player by the best model, reported with its Spearman correlation with the number of listed positions. A misplaced player is an unlisted position whose score reaches that position's threshold. Validation: share of flagged pairs whose EA rating at the suggested position is at least the player's lowest listed-position rating, compared with an equally sized random control of unlisted, unflagged pairs; the flagged share should exceed the control share.

**Why:** the per-position ratings are not fed to the model, but they are NOT independent evidence: a linear regression of a rating on the 34 attributes gives R2 = 0.999 (ST, CB, LM), so ratings are an EA formula of the same attributes. The validation is therefore a consistency check against EA's own position weighting, not proof of real playing ability. Two further caveats found in the run: EA gives left and right twins the same rating, so a left/right swap suggestion (LB for an RB) is confirmed by construction and must be excluded; and EA's full-back and CDM ratings weigh largely the same defensive attributes, so confirmed full-back to CDM suggestions partly reflect EA's formula.

**Alternatives rejected:** qualitative case studies only.

**Evidence (R1, notebook sections 9 and 12):**

- Versatility: Spearman rho = 0.39 (p < 1e-100) between predicted and listed counts, with systematic over-prediction (2.21 versus 1.69; 47% of single-position players get two or more predicted). The score measures "positions the attribute profile allows" more than EA's listing.
- Misplaced players: 3,038 flagged pairs on 1,775 of the 3,170 test players. Rated at least the lowest listed rating: 83.1% flagged versus 18.1% control. 861 flags are left/right swaps, always confirmed; without them, **76.4% flagged versus 16.9% control** (2,177 and 2,995 pairs): the signal holds.
- Top cases (`report/misplaced_players.tex`) are midfielders moving between CM, CDM and CAM, and wide midfielders suggested at CAM: plausible to a football fan.
- Proximity matrix (section 12, close if co-listed by at least 15% in either direction, training labels only): 18 close pairs out of 45; borderline CB-WB 14%, CDM-CAM 12%. 1,238 players (7.8% of all, 15% of the 8,213 multi-position players) list two distant positions, so 85% of multi-position players only combine close roles; the most frequent distant pairs are CDM + CAM (276, borderline), FB + CDM (216), FB + CM (197), CB + CM (179), CDM + WM (176), CM + ST (57). Among flagged suggestions, 2,094 are close (76.5% confirmed), 83 distant (74.7% confirmed): hidden versatile players (`report/hidden_versatile.tex`) are mostly full-backs suggested at CDM or CM and the reverse.

## 7. Results summary

Tables and graphs to put in the report: model comparison table, per-position F1 figure, hyperparameter versus score table or figure, misplaced-players table.

Files: `report/model_comparison.tex`, `report/best_parameters.tex`, `report/misplaced_players.tex`, `report/hidden_versatile.tex`; figures `per_position_f1.pdf`, `hyperparameters.pdf`, `co_occurrence.pdf`, `proximity_matrix.pdf` in `report/figures/`.

| Model (test)    | Macro-F1 | Micro-F1 | Samples-F1 | Hamming loss | Subset accuracy |
| --------------- | -------- | -------- | ---------- | ------------ | --------------- |
| RF native       | 0.520    | 0.642    | 0.690      | 0.100        | 0.338           |
| RF One-vs-Rest  | 0.520    | 0.645    | 0.688      | 0.097        | 0.347           |
| k-NN            | 0.507    | 0.624    | 0.674      | 0.107        | 0.337           |
| SVM One-vs-Rest | 0.503    | 0.642    | 0.684      | 0.098        | 0.320           |
| Gaussian NB     | 0.430    | 0.524    | 0.527      | 0.146        | 0.198           |
| Baseline        | 0.207    | 0.215    | 0.211      | 0.879        | 0.000           |

- Best model on CV: RF native (0.527), tied with RF One-vs-Rest on the test bootstrap; SVM and k-NN are slightly but significantly behind; all four are about 2.5 times the baseline macro-F1. NB is clearly last (correlated attributes break its independence assumption).
- Per position (RF native, test F1): CB 0.88, ST 0.87, CM 0.77, CDM 0.72; LB 0.65, CAM 0.61, RB 0.60, LM/RM 0.55 to 0.56; RW 0.32, LW 0.30, CF 0.24, LWB 0.14, RWB 0.08. Rare positions drag macro-F1 down.
- Native multi-label versus One-vs-Rest: no gain (0.520 both on test, 0.527 versus 0.522 on CV, within one standard deviation). The label structure seen in 2b is already carried by the attributes.

## 8. Discussion

Expected limits to examine: no preferred foot, so left/right pairs (LM/RM, LB/RB) are nearly indistinguishable; rare positions give unstable F1; labels are EA's annotations, not match outcomes; thresholds tuned on the same out-of-fold scores are slightly optimistic.

- **Left/right is the largest error source (measured, R1 section 10):** merging the twins on predictions and labels, without refitting, removes 35% of the label errors of RF native (4,425 to 2,888) and raises macro-F1 from 0.52 to 0.62 (micro 0.64 to 0.72). Merging wing-backs into full-backs only removes 7% of the errors (macro-F1 0.59). The missing information is the preferred foot: checked, none of the four CSV files has a foot, weak-foot or work-rate column (2026-11-23), so no preprocessing of the 29 attributes can recover it.
- **Learning the merged target directly brings nothing (R2, section 11):** refitting the two best models on the 10 merged labels gives test macro-F1 0.628 and 0.626, versus 0.622 and 0.626 for the post-hoc merge. The post-hoc merge is enough for the report.
- **Errors are mostly plausible:** with the proximity matrix (section 12), only 4.2% of the wrong extra positions of RF native are distant from every listed position (NB 14.5%), and 13% of its missed positions are distant from every predicted one (NB 44%). The models confuse neighboring roles, not lines of the pitch.
- **Rare positions** (LWB, RWB, CF) stay poor even after merging: WB F1 0.20, CF 0.24, W 0.41. With 38 test examples, these F1 values are also unstable.
- **Hyperparameter sensitivity:** forests and NB are flat; the SVM and k-NN optima, on the grid edge in R1, are inside the extended R4 grids with no gain, so the ranking does not depend on the grid choice.
- **Optimism:** the thresholds are tuned on the same out-of-fold scores as the CV estimate, but test scores land within 0.007 of the CV ones, so the optimism is small.
- **Is a different preprocessing worth it?** Unlikely to change the conclusions. Four very different models converge to 0.50 to 0.52 macro-F1, which points to the information content of the attributes, not to their preprocessing. Candidates, from most to least useful: (1) done in R4: extending the SVM and k-NN grids gained nothing; (2) decorrelate the attributes for Naive Bayes (PCA whitening), a pedagogic check of its independence assumption that could lift NB but not past the forests; (3) summing the `+n`/`-n` modifiers instead of keeping the base value (3.7% of players, median delta 2 points: negligible expected effect).
- **Next steps with more time:** a source with the preferred foot (FIFA 19 and later datasets have it), class weights or label merging for the rare positions, and per-position costs for the recruiter instead of equal-cost F1.

## Run log

One row per experiment worth remembering (including failures). Reference the run id in the sections above.

| Run | Date       | What changed                                                                                                                  | Result                                                                                                                     | Notebook cell / figure               |
| --- | ---------- | ----------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------- | ------------------------------------ |
| R1  | 2026-11-23 | Full run: 29 attributes, grids of section 3, 5-fold CV, test once                                                             | Best CV RF native 0.527; test macro-F1 0.520; four best tied                                                               | Sections 3 to 10, all figures        |
| R2  | 2026-11-23 | Left/right merged target (10 labels), two best models refitted, thresholds retuned                                            | Test macro-F1 0.628 / 0.626 versus post-hoc 0.622 / 0.626: no gain                                                         | Section 11                           |
| R3  | 2026-11-23 | Proximity matrix (15% co-listing threshold), error and suggestion types                                                       | Big false positives 4.2% (RF native); 76.4% versus 16.9% without swaps                                                     | Section 12, `proximity_matrix.pdf`   |
| R4  | 2026-11-26 | Self-contained notebook (plumbing inlined), SVM and k-NN grids extended, paired test bootstrap, two-row hyperparameter figure | SVM unchanged (C=0.3, gamma=0.1, now inside); k-NN best k=150 (+0.001 CV); forests tied, SVM and k-NN significantly behind | Sections 6 and 7, `grid_results.csv` |

## Open questions

- ~~Keep all 34 attributes or drop the 5 goalkeeper attributes?~~ Resolved: dropped, see section 1, Decision 6.
- ~~Extend the SVM and k-NN grids?~~ Done in R4, no gain.
- Run the PCA-whitening check for Naive Bayes for the discussion?
