import numpy as np

def svd_2x2_singular_values(A: np.ndarray) -> tuple:
    A = np.asarray(A, dtype=float)

    # Step 1: Compute A.T @ A
    B = A.T @ A

    a = B[0, 0]
    b = B[0, 1]
    d = B[1, 1]

    # Step 2: Calculate Jacobi rotation angle
    theta = 0.5 * np.arctan2(2 * b, a - d)

    c = np.cos(theta)
    s = np.sin(theta)

    # Step 3: Construct V
    V = np.array([[c, -s],
                  [s,  c]])

    # Step 4: Calculate singular values
    AV = A @ V
    S = np.linalg.norm(AV, axis=0)

    # Step 5: Calculate U
    U = np.zeros((2, 2))

    if S[0] == 0:
        return np.eye(2), S, V.T

    U[:, 0] = AV[:, 0] / S[0]

    if S[1] > np.finfo(float).eps * S[0] * 2:
        U[:, 1] = AV[:, 1] / S[1]
    else:
        # Handle a zero or numerically negligible singular value
        U[:, 1] = [-U[1, 0], U[0, 0]]
        S[1] = 0

    return U, S, V.T