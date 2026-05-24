import numpy as np

ages = np.array([[16,21,19,22,20],
                 [24,27,57,24,25]])

#? Boolean indexing
# teenagers = ages[ages < 18]
# print(teenagers)

# adults = ages[(ages >= 18) & (ages < 27)]
# print(adults)

# other = ages[ages >= 35]
# print(other)

# odd_ages = ages[ages % 2 != 0]
# print(odd_ages)

#? Retain original the shape of the array (np.where)
#? But a lot slower than boolean indexing
teenager = np.where(ages <= 18, ages, -1)
print(teenager)