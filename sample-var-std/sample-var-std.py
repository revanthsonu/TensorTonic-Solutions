import numpy as np
import math

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    # Write code here
    n = len(x)
    mean = sum(x)/n
    var=  sum((i-mean)**2 for i in x) / (n-1)
    return {"variance":var, "standard_deviation":math.sqrt(var)}