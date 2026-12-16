import numpy as np

def bernoulli_pmf_and_moments(x: list, p: float) -> dict:
    """
    Returns a dictionary with pmf, mean, and variance.
    """
    # Write code here
    
    x_arr = np.asarray(x, dtype = float)
    pmf = np.where(x_arr == 1, p, np.where(x_arr == 0, 1.0-p, 0.0))

    return {
        "pmf":pmf,
        "mean" : float(p),
        "variance": float(p*(1.0-p))
    }