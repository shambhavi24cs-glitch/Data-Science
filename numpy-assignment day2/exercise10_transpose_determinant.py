import numpy as np

matrix = np.array([
    [1, 2, 3],
    [0, 1, 4],
    [5, 6, 0]
])

print("Original Matrix:")
print(matrix)

print("\nTranspose:")
print(matrix.T)

print("\nDeterminant:")
print(np.linalg.det(matrix))