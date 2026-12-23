import numpy as np
def matrixmul(a:list[list[int|float]],
              b:list[list[int|float]])-> list[list[int|float]]:
    a_col = np.shape(a)[1]
    b_row = np.shape(b)[0]
    if a_col == b_row:
        c = np.linalg.matmul(a,b)
    else:
        return -1
    return c.tolist()