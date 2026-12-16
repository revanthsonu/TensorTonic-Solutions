import math

def binomial_pmf_cdf(n: int, p: float, k: int) -> dict:
    """
    Returns a dictionary with pmf and cdf.
    """
    # Write code here
    def pmf_at(i:int)->float:
        return math.comb(n,i)*p**i*(1.0-p)**(n-i)

    pmf = pmf_at(k) if 0<=k<=n else 0.0
    cdf = sum(pmf_at(i) for i in range(0,min(k,n)+1)) if k>=0 else 0.0

    return {"pmf":float(pmf), "cdf":float(cdf)}