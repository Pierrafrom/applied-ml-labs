# INL3: Neural networks and deep learning

Written assignment, 2 credits, file upload. Deadline: Monday 2026-12-21, 11:59 (confirmed on Canvas).
Source: course page (verbatim, minus Canvas boilerplate).

The assignment covers the assessment of understanding different aspects of applying and evaluating the performances of neural networks and deep learning algorithms.

In this assignment, you will use the MNIST handwritten digits database to develop neural networks and deep learning models for image classification.

## Data description

The MNIST database of handwritten digits has a training set of 60,000 examples and a test set of 10,000 samples. Each training example is of size 28x28 pixels. The data set can be loaded from `tensorflow.keras.datasets`, already implemented in the notebook (no local data folder needed).

You have to solve the image classification problem in the given Jupyter Notebook templates, kept pristine in [`templates/`](templates/): `Neural_Networks.ipynb` and `Deep_Learning_CNN.ipynb`.

## Your task

1. Feature extraction from images for neural networks and deep learning.
1. Build your network architectures for neural networks and deep learning.
1. Evaluate the performances of the models.
1. Submit your code and a report.

## Instructions for the report

- The report should be no more than **4 pages**.
- Write briefly about your implementation approach that includes:
  - the problem formulation;
  - how you sample your training and test data sets;
  - description of the feature transformation process;
  - description of the neural network and deep learning architectures, including parameters and hyperparameters;
  - which evaluation metrics are used for comparison, and why.
- A summary of the results. Present your results using **tables and graphs**.
- Discussion on the performances of the algorithms, e.g., the limitations of your approach, performance with respect to the chosen values of the hyperparameters, etc.

## Deliverables

The file name for both code and report should be `DVA263_INL3_Group_Id` (replace `Group_Id` with the real group id at submission).

Decided 2026-12-14 and checked against the Canvas assignment page the same day (single file upload, any file type, no rubric; the Canvas template zip is byte-identical to `templates/`): both template notebooks are completed and submitted, `DVA263_INL3_1_Neural_Networks.ipynb` and `DVA263_INL3_1_Deep_Learning_CNN.ipynb`, with one report `DVA263_INL3_1.pdf`, in one zip.

## Working files

- [`DVA263_INL3_1_Neural_Networks.ipynb`](DVA263_INL3_1_Neural_Networks.ipynb) and [`DVA263_INL3_1_Deep_Learning_CNN.ipynb`](DVA263_INL3_1_Deep_Learning_CNN.ipynb): the two instructor templates, completed (group id 1), outputs stripped. Run the ANN notebook first: the CNN notebook's final comparison reads its test results.
- [`executed/`](executed/): the same two notebooks with their outputs (run R3 of `NOTES.md`).
- [`report/DVA263_INL3_1.pdf`](report/DVA263_INL3_1.pdf): the report; [`report/DVA263_INL3_1_fr.pdf`](report/DVA263_INL3_1_fr.pdf): the same in French.
- [`PLAN.md`](PLAN.md): one-page plan and step checklist.
- [`templates/`](templates/): the two instructor notebooks, untouched reference.
- `report/`: LaTeX report, IEEE conference layout (`main.tex`, `figures/`, `results/` written by the notebooks), local only (git-ignored, only the final PDF is versioned); build with `latex/compile.sh inl3`.
- [`NOTES.md`](NOTES.md): decision log, one section per report section (see [`docs/workflow.md`](../docs/workflow.md)).
