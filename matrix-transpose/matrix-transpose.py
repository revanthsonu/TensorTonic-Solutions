import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    # Write code here
    src = np.array(A)
    n, m = src.shape
    op = np.empty((m,n), dtype = src.dtype)
    for i in range(n):
        op[:, i] = src[i,:]
    return op
