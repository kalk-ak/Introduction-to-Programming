import numpy as np
import time
A = np.random.normal(size=(2000, 2000))
B = np.random.normal(size=(2000, 2000))
C = np.random.normal(size=(2000, 2000))

start = time.time()
LHS = (A @ B) @ C
end = time.time()
print(f"Left hand side itme = {end - start}")

start = time.time()
RHS = A @ (B @ C)
end = time.time()
print(f"RHS time = {end - start}")