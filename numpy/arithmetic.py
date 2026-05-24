import numpy as np

#* Scaler arithmetic -> Single value to entire values

array = np.array([1.01,2.67,3.14])

# print(array + 1) # 1 is added to each value of the array
# print(array - 2)
# print(array * 3)
# print(array / 4)
# print(array ** 5)

#* Vectorized Math function -> Single dimension

# print(np.sqrt(array))
# print(np.round(array))
# print(np.floor(array))
# print(np.ceil(array))
# print(np.pi)

#* Exercise

# radii = np.array([1,2,3,4,5])
# area = (np.pi * (radii ** 2))
# print(area)

#* Element-wise arithmetic

# array1 = np.array([1,2,3])
# array2 = np.array([4,5,6])

# print(array1 + array2)
# print(array1 - array2)
# print(array1 * array2)
# print(array1 / array2)
# print(array1 ** array2)

#* Comparison operators

# scores = np.array([67,89,46,100])

# scores[scores < 50] = 0
# print(scores)