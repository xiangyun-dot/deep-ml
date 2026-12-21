import numpy as np
def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:
    n_row, n_col = len(matrix), len(matrix[0])
    if mode == 'row':
        mean_row = []
        for i in range(n_row):
            sum = 0
            for j in range(n_col):
                sum += matrix[i][j]
            mean_row.append(sum/n_col)
        return mean_row
    if mode == 'column':
        mean_col = []
        for i in range(n_col):
            sum = 0
            for j in range(n_row):
                sum += matrix[j][i]
            mean_col.append(sum/n_row)
        return mean_col
    return []