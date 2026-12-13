import numpy

A = numpy.array([
    [23, -32, 98, 55, 90],
    [123, -322, 68, 67, 32],
    [266, -34, 43, 8, 32],
    [343, -352, 58, 65, 5],
    [231, -321, 938, 555, 970]
], dtype=float)

B = numpy.array([333322, 707724, 1272529, 1672457, 3372367], dtype=float)

sol = numpy.linalg.solve(A, B)
print('_'.join(str(round(x)) for x in sol))