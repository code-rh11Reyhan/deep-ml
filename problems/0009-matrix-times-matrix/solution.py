import numpy as np

def matrixmul(a:list[list[int|float]],
              b:list[list[int|float]])-> list[list[int|float]]:


    A = np.array(a, dtype = float)
    B = np.array(b, dtype = float)

    if (A.shape[1] != B.shape[0]):
        c = -1
    else:
        c = (A @ B).tolist()

    return c

	