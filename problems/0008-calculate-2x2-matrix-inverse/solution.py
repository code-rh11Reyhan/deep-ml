import numpy as np
def inverse_2x2(matrix: list[list[float]]) -> list[list[float]] | None:
    """
    Calculate the inverse of a 2x2 matrix.
    
    Args:
        matrix: A 2x2 matrix represented as [[a, b], [c, d]]
    
    Returns:
        The inverse matrix as a 2x2 list, or None if the matrix is singular
        (i.e., determinant equals zero)
    """
    # Your code here
    M = np.array(matrix, dtype = float)

    if np.linalg.matrix_rank(M)< M.shape[0]:
        return None

    else:
        return (np.linalg.inv(M)).tolist()