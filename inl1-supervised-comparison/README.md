# INL1: Comparison of the performance of different supervised models

Written assignment, 1.5 credits, file upload. Deadline: Monday 2026-11-30, 11:59 (submitted).
Source: course page (verbatim, minus Canvas boilerplate).

The assignment covers the assessment of understanding different aspects of applying and evaluating the performances of supervised machine learning algorithms.

You are going to use the FIFA 18 players database in this assignment to develop your machine-learning models using Naive Bayes Classifiers, Random Forest and Support Vector Machines algorithms.

## Data description

The database contains players featured in FIFA 18, with more than 17,000 players listed. Each player has 70+ attributes, including Player and Flag Images, Playing Position Data, and Attributes based on actual data from the latest EA's FIFA 18 game. Attributes include all player-style statistics like Dribbling, Aggression, GK Skills, etc. Player personal data like Nationality, Photo, Club, Age, Wage, Salary etc.

Dataset: `data/inl1-fifa18/` (see [`data/README.md`](../data/README.md)).

In addition to these three algorithms, you can also develop models using other algorithms, for example, Decision Tree and k-NN, but this is not mandatory.

## Your task

1. Define what problem you are going to solve with the data set.
1. Build machine learning models using the suggested algorithms.
1. Evaluate the performances of the models.
1. Submit your code and a report.

## Instructions for the report

- The report should be a maximum of **4 pages**.
- Write briefly about your implementation approach that includes:
  - the problem formulation;
  - how you sample your training and test data sets;
  - the values of the hyperparameters of each algorithm, and explain how and why you have chosen the values;
  - which model selection method is used (such as cross-validation or hold-out) and why;
  - which evaluation metrics are used for comparison, and why.
- A summary of the results. Present your results using **tables and graphs**.
- Discussion on the performances of the algorithms, e.g., the limitations of your approach, performance with respect to the chosen values of the hyperparameters, etc.

## Deliverables

The file name for both code and report should be `DVA263_INL1_Group_Id` (replace `Group_Id` with the real group id at submission). Group id is 1: `DVA263_INL1_1.ipynb` and `report/DVA263_INL1_1.pdf`.

## Working files

- [`DVA263_INL1_1.ipynb`](DVA263_INL1_1.ipynb): analysis notebook, self-contained (group id 1, final name), outputs stripped.
- [`executed/DVA263_INL1_1.ipynb`](executed/DVA263_INL1_1.ipynb): the same notebook with its outputs, as submitted (a rerun reproduces them exactly).
- [`report/`](report/): the final report PDFs, `DVA263_INL1_1.pdf` (English) and `DVA263_INL1_1_fr.pdf` (French), IEEE conference layout. The LaTeX sources and figures are local only (git-ignored); they build with `latex/compile.sh inl1` and `latex/compile.sh inl1 fr`.
- How to rerun the code from a clone (the report itself cannot be rebuilt): see "Reproducibility" in the [root README](../README.md).
- [`PLAN.md`](PLAN.md): one-page plan and step checklist.
- [`NOTES.md`](NOTES.md): decision log, one section per report section (see [`docs/workflow.md`](../docs/workflow.md)).
