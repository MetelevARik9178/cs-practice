import numpy

def make_table(rows, columns):
    arr = numpy.arange(rows * columns)
    matrix = arr.reshape(rows, columns)
    return matrix.tolist()

def rectangle(matrix, row_start, row_stop, column_start, column_stop):
    matrix = numpy.array(matrix)
    matrix_new = matrix[row_start:row_stop, column_start:column_stop]
    return matrix_new.tolist()

def replace_rectangle(matrix, row_start, row_stop, column_start, column_stop, value):
    matrixnp = numpy.array(matrix)
    matrixv = numpy.full((row_stop - row_start, column_stop - column_start), value)
    matrixnp[row_start:row_stop, column_start:column_stop] = matrixv
    return matrixnp.tolist()

def matrix_vector_product(matrix, vector):
    return (numpy.array(matrix) @ numpy.array(vector)).tolist()

def matrix_multiply(left, right):
    return (numpy.array(left) @ numpy.array(right)).tolist()

def transpose_matrix(matrix):
    matrixnp = numpy.array(matrix)
    return matrixnp.T.tolist()

def solve_system(matrix, vector):
    return numpy.linalg.solve(matrix, vector).tolist()

def tensor_channel_mean(tensor):
    return numpy.array(tensor).mean(axis=-1).tolist()

def point_distance(first, second):
    return numpy.linalg.norm(numpy.array(first) - numpy.array(second))


print(make_table(2, 3))