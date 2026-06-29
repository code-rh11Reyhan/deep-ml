import numpy as np

def transform_matrix(A, T, S):
    A = np.array(A, dtype=float)
    T = np.array(T, dtype=float)
    S = np.array(S, dtype=float)

    if np.linalg.matrix_rank(T) < T.shape[0]:
        return -1
	if np.linalg.matrix_rank(S) < S.shape[0]:
		return -1

    return (np.linalg.inv(T) @ A @ S).tolist()