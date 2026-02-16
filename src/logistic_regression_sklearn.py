import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, log_loss


X, y = make_classification(
    n_samples=2000, n_features=2, n_redundant=0, n_informative=2,
    n_clusters_per_class=1, class_sep=1.5, random_state=0
)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)

scaler = StandardScaler()
X_train_s = scaler.fit_transform(X_train)
X_test_s = scaler.transform(X_test)

clf = LogisticRegression(penalty=None, solver="lbfgs", max_iter=5000)
clf.fit(X_train_s, y_train)

proba = clf.predict_proba(X_test_s)[:, 1]
pred = (proba >= 0.5).astype(int)

print("sklearn accuracy:", accuracy_score(y_test, pred))
print("sklearn logloss :", log_loss(y_test, proba))
