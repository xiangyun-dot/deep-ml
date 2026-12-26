import numpy as np
def solve_jacobi(A: np.ndarray, b: np.ndarray, n: int) -> list:
    row, col = np.shape(A)
    x = np.zeros(col)
    diag = np.diag(A)
    for _ in range(n):
        x_new = np.zeros(col)
        for i in range(row):
            sum = 0
            for j in range(col):
                if i != j:
                    sum += A[i][j] * x[j]
            x_new[i] = 1/diag[i]*(b[i]-sum)
        x = x_new
    return x.tolist()