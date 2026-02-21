import numpy as np

def scalar_multiply(matrix: list[list[int|float]], scalar: int|float) -> list[list[int|float]]:
	M = np.array(matrix)

	result = scalar*M
	return result