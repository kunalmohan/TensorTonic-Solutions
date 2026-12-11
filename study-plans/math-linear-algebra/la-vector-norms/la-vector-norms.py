import numpy as np

def vector_norms(v: list) -> np.ndarray:
    """
    Returns a float64 array containing the L1, L2, and infinity norms.
    """
    l1=0
    l3=0
    for vi in v:
        l1+=np.abs(vi)
        l3=max(l3,abs(vi))
    vnp=np.array(v,dtype=float)
    l2=np.sqrt(float(np.dot(vnp,vnp)))
    return np.array([l1,l2,l3])
    