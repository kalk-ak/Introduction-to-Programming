import numpy as np
data = np.random.randint(0, 100, (100, 3))
Y = np.random.randint(0, 100, len(data))
design_data = np.c_[np.ones(len(data)), data]
beta = np.linalg.pinv(design_data) @ Y
print(beta)


