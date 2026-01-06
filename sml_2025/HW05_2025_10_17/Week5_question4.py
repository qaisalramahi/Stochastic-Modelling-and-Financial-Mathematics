import numpy as np
import matplotlib.pyplot as plt

def plot_qq(N,n_trials,p):
    j = np.random.binomial(n_trials, p, N)
    mean_j = np.mean(j)
    var_j = np.var(j)
    x = (j - mean_j) / np.sqrt(var_j)
    return x

N = 10000
n_trials = 5000
p = 0.5

X = plot_qq(N, n_trials, p)


normal_samples = np.random.normal(0, 1, N)


x_sorted = np.sort(X)
normal_sorted = np.sort(normal_samples)

  
plt.figure(figsize=(8, 6)) # Create a new figure for each call
plt.plot(normal_sorted, x_sorted, markersize=2, label='Data')
    
    # Add a y=x reference line
#lims = [np.min(normal_sorted), np.max(normal_sorted)]
#plt.plot(lims, lims, 'r--', label='y=x (Perfect Match)')
    
plt.xlabel("Standard Normal Quantiles")
plt.ylabel("Standardized Binomial Quantiles")
plt.title(f"Q-Q Plot (n={n_trials}, p={p}, N={N})")
plt.grid(True)
plt.legend()
plt.axis('equal') # Makes the x and y axes have the same scale
#plt.savefig('question4.png')
plt.show()

# Since the qq plot is approximately a straight line,
# we can conclude that the standardized binomial distribution
# closely follows a standard normal distribution for the given parameters.