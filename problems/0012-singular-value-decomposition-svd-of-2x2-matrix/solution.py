
import numpy as np

def svd_2x2_singular_values(A: np.ndarray) -> tuple:
    A = np.asarray(A, dtype=float)

    G = A.T @ A
    a, b, d = G[0, 0], G[0, 1], G[1, 1]

    if b == 0:
        c, s = 1.0, 0.0
    else:
        tau = (d - a) / (2.0 * b)

        t = np.copysign(1.0, tau) / (
            abs(tau) + np.hypot(1.0, tau)
        )

        c = 1.0 / np.sqrt(1.0 + t * t)
        s = t * c

    # Correct Jacobi rotation
    V = np.array([
        [c, s],
        [-s, c]
    ])

    B = A @ V

    S = np.linalg.norm(B, axis=0)

    # Sort descending
    if S[0] < S[1]:
        S = S[::-1]
        B = B[:, ::-1]
        V = V[:, ::-1]

    # Construct U safely
    U = np.zeros((2, 2))

    if S[0] > 0:
        U[:, 0] = B[:, 0] / S[0]

    if S[1] > 0:
        U[:, 1] = B[:, 1] / S[1]
    elif S[0] > 0:
        U[:, 1] = [-U[1, 0], U[0, 0]]
    else:
        U = np.eye(2)

    return U, S, V.T
