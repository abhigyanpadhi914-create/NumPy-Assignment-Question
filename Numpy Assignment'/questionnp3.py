import numpy as np
# Create array from 1 to 12
a = np.arange(1, 13)
# Reshape into (3,4)
print("Shape (3,4):")
print(a.reshape(3, 4))
# Reshape into (2,6)
print("\nShape (2,6):")
print(a.reshape(2, 6))
# Reshape into (2,3,2)
print("\nShape (2,3,2):")
print(a.reshape(2, 3, 2))