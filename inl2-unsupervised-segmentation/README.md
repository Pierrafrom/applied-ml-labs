# INL2: Problem solving with unsupervised learning

Written assignment, 1 credit, file upload. Deadline: Monday 2026-12-07, 11:59 (submitted).
Source: course page (verbatim, minus Canvas boilerplate).

The assignment covers the assessment of understanding different aspects of applying and evaluating the performances of unsupervised machine learning algorithms.

You are going to use the Market Segmentation data set in this assignment to develop unsupervised learning models to give recommendations like saving plans, loans, wealth management, etc., on target customer groups.

## Data description

In marketing, market segmentation is the process of dividing a broad consumer or business market, usually consisting of existing and potential customers, into subgroups of consumers based on some shared characteristics. The sample dataset summarizes the usage behaviour of about 9000 active credit cardholders during the last six months. The file is at a customer level with 18 behavioural variables.

Dataset: `data/inl2-market-segmentation/` (see [`data/README.md`](../data/README.md)).

## Your task

1. Define how you can give recommendations like saving plans, loans, wealth management, etc., on target customer groups.
1. Develop recommendation models using unsupervised learning algorithms.
1. Evaluate the performances of the models.
1. Submit your code and a report.

Note: models for customer groups should be developed using clustering algorithms, i.e., **Hierarchical clustering and DBSCAN**. You can use k-means or others, but it is not required. Cluster data visualization can be done using **PCA and t-SNE**.

## Instructions for the report

- The report should be no more than **4 pages**.
- Write briefly about your implementation approach that includes:
  - the problem formulation;
  - how you sample your training and test data sets;
  - the values of the hyperparameters of each algorithm, and explain how and why you have chosen the values;
  - which model selection method is used and why;
  - which evaluation metrics are used for comparison, and why.
- A summary of the results. Present your results using **tables and graphs**.
- Discussion on the performances of the algorithms, e.g., the limitations of your approach, performance with respect to the chosen values of the hyperparameters, etc.

## Deliverables

The file name for both code and report should be `DVA263_INL2_Group_Id` (replace `Group_Id` with the real group id at submission). Group id is 1: `DVA263_INL2_1.ipynb` and `report/DVA263_INL2_1.pdf`.

## Working files

- [`DVA263_INL2_1.ipynb`](DVA263_INL2_1.ipynb): analysis notebook, self-contained (group id 1, final name), outputs stripped.
- [`executed/DVA263_INL2_1.ipynb`](executed/DVA263_INL2_1.ipynb): the same notebook with its outputs, as submitted (a rerun reproduces them exactly).
- How to rerun the code from a clone (the report itself cannot be rebuilt): see "Reproducibility" in the [root README](../README.md).
- [`PLAN.md`](PLAN.md): one-page plan and step checklist.
- [`report/`](report/): the final report PDFs, `DVA263_INL2_1.pdf` (English) and `DVA263_INL2_1_fr.pdf` (French), IEEE conference layout. The LaTeX sources and figures are local only (git-ignored); they build with `latex/compile.sh inl2` and `latex/compile.sh inl2 fr`.
- [`NOTES.md`](NOTES.md): decision log, one section per report section (see [`docs/workflow.md`](../docs/workflow.md)).
