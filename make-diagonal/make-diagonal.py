import numpy as np

def make_diagonal(v: list) -> np.ndarray:
    """
    Returns a NumPy array with shape (N, N).
    """
    # Write code here
    # v = np.asarray(v)
    # n = v.size
    # out = np.zeros((n,n),dtype = v.dtype)
    # i = np.arange(n)
    # out[i,i] = v
    # return out.tolist()

    return np.diagflat(v).tolist()