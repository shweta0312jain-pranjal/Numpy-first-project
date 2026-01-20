import numpy as np
from numpy import random

arr = np.array([1, 2, 3, 4, 5])
print(arr)
print(type(arr))
print(arr.dtype)
print(arr[0])
print(arr[2:4])
for i in arr:
    print(i)

arr1 = np.array([[1, 2, 3, 5], [3, 4, 5, 6]])
print(arr1.shape)
print(arr1.reshape(8, 1))

arr2 = np.array([1, 2, 3, 4, 4])
arr3 = np.concatenate((arr, arr2))
print(arr3)
 
x = np.where(arr == 4)
print(x)
print(np.sort(arr))

print(random.randint(100))

print(np.arange(3)+1)

data_type = [('name', 'S15'), ('class', int), ('height', float)]
students_details = [('James', 5, 48.5), ('Nail', 6, 52.5), ('Paul', 5, 42.10), ('Pit', 5, 40.11)]

students = np.array(students_details, dtype=data_type)

print("Original Array")
print(students)

print("\nSort by height")
sorted_students = np.sort(students, order = 'height')
print(sorted_students)