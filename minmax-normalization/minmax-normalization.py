import numpy as np

def minmax_scale(X: list, axis: int = 0, eps: float = 1e-12) -> np.ndarray:
    """
    Returns a floating-point NumPy array matching the shape of X.
    """
    # Write code here
    
    X_arr = np.asarray(X,dtype=np.float64)
    x_min = np.min(X_arr, axis = axis, keepdims = True)
    x_max = np.max(X_arr, axis = axis, keepdims = True)
    x_range = x_max - x_min

    safe = np.where(x_range<=eps,1.0,x_range)
    scaled = (X_arr - x_min)/ safe

    return np.where(x_range <= eps, 0.0, scaled)