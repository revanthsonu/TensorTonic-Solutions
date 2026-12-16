import numpy as np

def matrix_normalization(matrix: list, axis=None, norm_type: str = "l2") -> np.ndarray:
    """
    Returns a NumPy array with the same shape as matrix.
    """
    # Write code here
    X = np.asarray(matrix, dtype = float)
    if norm_type == 'l1':
        n = np.sum(np.abs(X),axis = axis, keepdims = True)
    elif norm_type == 'l2':
        n = np.sqrt(np.sum(X*X, axis = axis, keepdims = True))
    elif norm_type == 'max':
        n = np.max(np.abs(X),axis = axis, keepdims = True)
    n = np.where(n == 0,1.0,n)
    return X/n