import numpy as np
a = np.array([
    [11, 22, 33],
    [44, 55, 66],
    [77, 88, 99]
])
# First column
print("First Column:")
print(a[:, 0])
# Last row
print("Last Row:")
print(a[-1])
# Sub-array
print("Sub-array:")
print(a[0:2, 1:3])