# Logistic Regression: Scratch vs scikit-learn

Binary logistic regression implemented from scratch (NumPy) and compared to scikit-learn on a real dataset.

## Structure
- `src/logistic_regression_scratch.py` – NumPy implementation (GD, optional L2)
- `scripts/sklearn_logreg.py` – scikit-learn baseline
- `scripts/compare_on_dataset.py` – identical preprocessing + metrics + scratch loss plot

## Setup
```bash
pip install -r requirements.txt