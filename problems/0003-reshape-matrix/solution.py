import numpy as np

def reshape_matrix(a: list[list[int|float]], new_shape: tuple[int, int]) -> list[list[int|float]]:
	#Write your code here and return a python list after reshaping by using numpy's tolist() method
	A = np.array(a)
	try:
		reshaped_matrix = np.reshape(A, new_shape)
	except ValueError:
		return []
	return reshaped_matrix

