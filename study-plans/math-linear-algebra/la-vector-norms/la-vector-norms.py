import numpy as np

def vector_norms(v: list) -> np.ndarray:
    """
    Returns a float64 array containing the L1, L2, and infinity norms.
    """
    vnp=np.asarray(v,dtype=np.float64)
    l1=np.sum(np.abs(vnp))
    l3=np.max(np.abs(vnp))
    l2=np.sqrt(np.sum(vnp**2))
    return np.array([l1,l2,l3], dtype=np.float64)
    