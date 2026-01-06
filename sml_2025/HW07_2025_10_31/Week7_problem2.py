# In this case E(X) = 0 
# So E(x^2) = Var(X) which is known to be dt

import numpy as np
import matplotlib.pyplot as plt

T = 1
N_values = np.logspace(1, 4, 10000, dtype=int)
results = []

for n in N_values:
    dt = T / n
    dW = np.random.normal(0, np.sqrt(dt), n)
    sum_sq = np.sum(dW**2)
    results.append(sum_sq)
    

plt.plot(N_values, results)
plt.xscale('log')
plt.axhline(y=T, color='r', linestyle='--', label='T = 1 (expected)')
plt.xlabel('n (number of steps)')
plt.ylabel(r'$\sum (\Delta W_i)^2$')
plt.title('Convergence of sum of squared Brownian increments')
plt.legend()
plt.grid()
plt.savefig('Question2.png')
plt.show()

N_values[-1]
results[-1]
print(f"For N = {N_values[-1]}, sum of squared increments = {results[-1]},")

# approaching 1 which is T