import numpy as np

def percentiles(x, q):
    s = np.sort(x)
    r = np.asarray(q) / 100 * (len(s) - 1)
    l = np.floor(r).astype(int)
    u = np.ceil(r).astype(int)
    w = r - l
    return (1 - w) * s[l] + w * s[u]