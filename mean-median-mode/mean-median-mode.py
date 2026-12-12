from collections import Counter
import numpy as np

def mean_median_mode(x: list) -> dict:
    """
    Returns a dictionary with mean, median, and mode.
    """
    # Write code here
    arr = np.array(x, dtype = np.float64)
    counts = Counter(arr.tolist())
    top = max(counts.values())
    return {
        "mean":float(np.mean(arr)),
        "median":float(np.median(arr)),
        "mode":float(min(v for v,c in counts.items() if c==top)),
    }