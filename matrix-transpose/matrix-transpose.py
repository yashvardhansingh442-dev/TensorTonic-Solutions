import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    m, n = len(A), len(A[0])
    return np.array([[A[i][j] for i in range(m)] for j in range(n)])