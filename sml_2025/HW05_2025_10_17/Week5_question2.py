import numpy as np
import matplotlib.pyplot as plt
from scipy.special import factorial

def stirling_approx(n):
    if n==0:
        return 1
    return np.sqrt(2 *np.pi *n) * (n/np.e)**n

relative_errors = []
n_values = np.arange(1, 101)
for n in n_values:
    exact = factorial(n)
    approx = stirling_approx(n)
    relative_error = np.abs(exact - approx) / exact
    relative_errors.append(relative_error)
log_n = np.log(n_values)
log_err = np.log(relative_errors)
fit_coeffs = np.polyfit(log_n, log_err, 1)
slope = fit_coeffs[0]
intercept = fit_coeffs[1]
constant = np.exp(intercept)

print(f"The slope of the line is: {slope:.4f}")
print(f"The intercept of the line is: {intercept:.4f}")
print(f"The constant is: {constant:.4f}")


plt.figure(figsize=(10, 6))
plt.loglog(n_values, relative_errors, label='Relative Error Over Time', color='blue')
plt.xlabel('n')
plt.ylabel('Relative Error')
plt.title('Stirling Approximation Relative Error')
plt.grid(True, which='both')
plt.legend()
#plt.savefig('question2.png')
plt.show()


# Yes it is a straight line 
# Slope is circa -1 which means error scales with 1/n
# which means the next term in the approximation is of order 1/n
