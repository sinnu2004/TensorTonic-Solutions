import numpy as np

def percentiles(x: list, q: list) -> np.ndarray:
    """
    Returns a NumPy array of percentiles.
    """
    # Write code here
    x = np.asarray(x)
    q = np.asarray(q)
    res = []
    for i in q : 
        i = i/100
        r = np.quantile(x,i)
        res.append(r)
    res = np.asarray(res)
    return res