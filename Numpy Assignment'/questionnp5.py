import numpy as np
import random
# 1D array containing numbers from 1 to 10 in random order
arr1 = np.array(random.sample(range(1, 11), 10))
print("1D Array:")
print(arr1)
# 2D array of shape (3,3) containing numbers from 1 to 9 in random order
arr2 = np.array(random.sample(range(1, 10), 9)).reshape(3, 3)
print("\n2D Array:")
print(arr2)