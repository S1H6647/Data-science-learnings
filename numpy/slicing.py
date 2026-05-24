import numpy as np

array = np.array([[1,2,3,4], 
                  [5,6,7,8], 
                  [9,10,11,12], 
                  [13,14,15,16]])

# print(array[::-1])

#? (row, column)
q1 = array[:2, :2]
print(q1)

q2 = array[:2, 2:]
print(q2)

q3 = array[2:, :2]
print(q3)

q4 = array[2:, 2:]
print(q4)