import numpy as np

arr = np.arange(1, 21)

even_numbers = arr[arr % 2 == 0]

print("Original Array:")
print(arr)

print("\nEven Numbers:")
print(even_numbers)