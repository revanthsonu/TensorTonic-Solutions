import numpy as np

def covariance_matrix(X: list) -> np.ndarray:
    """
    Returns the covariance matrix as a NumPy array.
    """
    # Write code here
    X = np.asarray(X, dtype = float)
    n = X.shape[0]
    Xc = X - X.mean(axis = 0)
    return (Xc.T @ Xc)/(n-1)