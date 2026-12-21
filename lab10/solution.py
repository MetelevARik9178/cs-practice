import numpy

def make_table(rows, columns):
    arr = numpy.array(matrix)
    matrix = arr.reshape(rows, columns)
    return matrix

def rectangle(matrix, row_start, row_stop, column_start, column_stop):
    matrix = numpy.array(matrix)
    matrix_new = matrix[row_start:row_stop, column_start:column_stop]
    return matrix_new

def replace_rectangle(matrix, row_start, row_stop, column_start, column_stop, value):
    matrixnp = numpy.array(matrix)
    matrixv = numpy.full((row_stop - row_start, column_stop - column_start), value)
    matrixnp[row_start:row_stop, column_start:column_stop] = matrixv
    return matrixnp

def matrix_vector_product(matrix, vector):
    return matrix @ vector

def matrix_multiply(left, right):
    return left @ right

def transpose_matrix(matrix):
    matrixnp = numpy.array(matrix)
    return matrixnp.T

def solve_system(matrix, vector):
    return numpy.linalg.solve(matrix, vector)

def tensor_channel_mean(tensor):
    return tensor.mean(axis=-1)

def point_distance(first, second):
    return numpy.linalg.norm(first, second)