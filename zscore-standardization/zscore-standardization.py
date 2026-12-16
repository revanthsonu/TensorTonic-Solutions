import numpy as np

def zscore_standardize(X: list, axis: int = 0, eps: float = 1e-12) -> np.ndarray:
    """
    Returns population Z-scores as a NumPy array matching the shape of X.
    """
    # Write code here
    arr = np.asarray(X, dtype = float)
    mean = arr.mean(axis = axis, keepdims = True)
    std = arr.std(axis = axis, keepdims = True)
    return (arr-mean)/np.maximum(std,eps)