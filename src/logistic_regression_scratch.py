import numpy as np

def sigmoid(z):
    z = np.clip(z, -500,500)
    return 1.0 / (1.0 + np.exp(-z))

class LogisticRegressionScratch:
    def __init__(self, lr=0.1, n_iters=2000, fit_intercept = True, l2= 0.0):
        self.lr = lr
        self.n_iters = n_iters
        self.fit_intercept = fit_intercept
        self.l2 = l2
        self.w = None
        self.b = 0.0
        self.loss_history = []

    def _nll(self, y, p):
        eps = 1e-12
        p = np.clip(p, eps, 1 - eps)
        nll = -np.mean(y*np.log(p) + (1-y) * np.log(1-p))
        if self.l2 > 0:
            nll += (self.l2 / 2.0) * np.sum(self.w ** 2)
        return nll

    def fit(self, X, y):
        X = np.asarray(X, dtype = float) #(n,d)
        y = np.asarray(y, dtype = float).reshape(-1)

        n, d = X.shape # samples/features
        self.w = np.zeros(d) #(d,)
        self.b = 0.0

        for _ in range(self.n_iters):
            z = X @ self.w + (self.b if self.fit_intercept else 0.0)
            p = sigmoid(z)
            grad_w = (X.T @ (p-y)) / n
            grad_b = np.mean(p-y) if self.fit_intercept else 0.0

            if self.l2 > 0:
                grad_w += self.l2 * self.w

            self.w -= self.lr * grad_w
            self.b -= self.lr * grad_b

            self.loss_history.append(self._nll(y,p))

        return self

    def predict_proba(self, X):
        X = np.asarray(X, dtype = float)
        z = X @ self.w +(self.b if self.fit_intercept else 0.0)
        p = sigmoid(z)
        return np.vstack([1-p, p]).T

    def predict(self, X, threshold = 0.5):
        return(self.predict_proba(X)[:,1] >= threshold).astype(int)