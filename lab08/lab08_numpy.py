import numpy as np

def reshape_rows(values, width):
    values = np.asarray(values, dtype=float)
    padding = width - (values.size % width)
    if padding < width:
        values = np.append(values, [0.0] * padding)
    values = values.reshape(-1, width)
    return values

def block(matrix, rows, columns):
    matrix = np.asarray(matrix, dtype=float)
    res = matrix[np.ix_(rows, columns)]
    return res

def column_means(matrix):
    matrix = np.asarray(matrix, dtype=float)
    return np.mean(matrix, axis = 1)