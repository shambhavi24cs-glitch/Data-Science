import numpy as np

arr = np.array([15, 42, 67, 89, 23, 95, 54, 12])

greater_than_50 = arr[arr > 50]

print("Original Array:")
print(arr)

print("\nElements Greater Than 50:")
print(greater_than_50)