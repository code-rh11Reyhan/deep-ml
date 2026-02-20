

import numpy as np

def matrix_dot_vector(a: np.ndarray, b: np.ndarray) -> np.ndarray:
	# Return a list where each element is the dot product of a row of 'a' with 'b'.
	# If the number of columns in 'a' does not match the length of 'b', return -1.
	A = np.array(a)
	B = np.array(b)
	if A.shape[1]!=B.shape[0]:
		return -1
	return np.dot(A, B)
