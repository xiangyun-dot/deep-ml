import numpy as np
def scalar_multiply(matrix: list[list[int|float]], scalar: int|float) -> list[list[int|float]]:
    # Your code here
    new_matrix = np.multiply(matrix, scalar)
    return new_matrix.tolist()