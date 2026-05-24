import numpy as np

# Aggregate functions = summarize data and typically 
# return a single value

array = np.array([[1,2,3,4,5],
                 [10,20,30,40,50]])

# print(np.sum(array))
# print(np.mean(array))
# print(np.std(array)) # Standard deviation
# print(np.var(array)) # Variance
# print(np.min(array))
# print(np.max(array))
# print(np.argmin(array)) # Position of min/max value (index)

print(np.sum(array, axis=0)) # Sum of columns
print(np.sum(array, axis=1)) # Sum of rows