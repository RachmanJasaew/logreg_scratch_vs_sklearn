import numpy as np
import matplotlib.pyplot as plt

from sklearn.datasets import fetch_openml, load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, log_loss
from sklearn.linear_model import LogisticRegression

from src.logistic_regression_scratch import LogisticRegressionScratch

def load_dataset():
    try:
        ds = fetch_openml(name="breast-w", version=1, as_frame=False)
        X = ds.data
        y = ds.target

        if y.dtype.kind in {"U", "S", "O"}:
            y = (y == "malignant").astype(int)
        else:
            y = y.astype(int)
        return X, y, "openml: breast-w"
    except Exception:
        ds = load_breast_cancer()
        return ds.data, ds.target, "sklearn: breast_cancer (fallback)"


X, y, name = load_dataset()
print("Dataset:", name, "| X:", X.shape, "| y:", y.shape)


X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y
)


imputer = SimpleImputer(strategy="median")
scaler = StandardScaler()

X_train = imputer.fit_transform(X_train)
X_test  = imputer.transform(X_test)

X_train = scaler.fit_transform(X_train)
X_test  = scaler.transform(X_test)


scratch = LogisticRegressionScratch(lr=0.1, n_iters=3000, fit_intercept=True, l2=0.0)
scratch.fit(X_train, y_train)

scratch_proba = scratch.predict_proba(X_test)[:, 1]
scratch_pred = (scratch_proba >= 0.5).astype(int)

print("\nSCRATCH")
print("accuracy:", accuracy_score(y_test, scratch_pred))
print("logloss :", log_loss(y_test, scratch_proba))


sk = LogisticRegression(penalty=None, solver="lbfgs", max_iter=5000)
sk.fit(X_train, y_train)

sk_proba = sk.predict_proba(X_test)[:, 1]
sk_pred = (sk_proba >= 0.5).astype(int)

print("\nSKLEARN")
print("accuracy:", accuracy_score(y_test, sk_pred))
print("logloss :", log_loss(y_test, sk_proba))


plt.figure()
plt.plot(scratch.loss_history)
plt.xlabel("Iteration")
plt.ylabel("NLL (train)")
plt.title("Scratch: NLL vs Iterations")
plt.show()