import numpy as np

def transform_matrix(A: list[list[int|float]], T: list[list[int|float]], S: list[list[int|float]]) -> list[list[int|float]]:
    T_row, S_row = np.shape(T)[0], np.shape(S)[0]
    if T_row == np.linalg.matrix_rank(T) and S_row == np.linalg.matrix_rank(S):
        transform_matrix_int = np.matmul(np.linalg.inv(T), A)
        transformed_matrix = np.matmul(transform_matrix_int, S)
    else:
        return -1
    return transformed_matrix.tolist()