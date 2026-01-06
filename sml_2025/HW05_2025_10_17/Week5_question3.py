import numpy as np
import matplotlib.pyplot as plt

def binomial_distribution(n, j, p):
    from scipy.special import comb
    q = 1 - p
    return comb(n, j) * (p ** j) * (q ** (n - j))

def x_values(n,j,p):
    x_j = j-n*p
    q = 1 - p
    std_dev = np.sqrt(n*p*q)
    x_j_normalized = x_j / std_dev
    return x_j_normalized

def y_values(n,j,p):
    P_nj = binomial_distribution(n, j, p)
    q = 1 - p
    std_dev = np.sqrt(n*p*q)
    y_j = P_nj * std_dev
    return y_j

def gaussian(x):
    return (1/np.sqrt(2*np.pi)) * np.exp(-0.5 * x**2)

fig, axes = plt.subplots(2, 2, figsize=(14, 6))

# comparison between n = 10 and n=100 for p=0.2 and p=0.5
n_values = [10, 100]
p_values = [0.2, 0.5]

plot_flag = 0

for n in n_values:
    for p in p_values:
        ax = axes.flatten()[plot_flag]
        j = np.arange(0, n+1)
        x = x_values(n, j, p)
        y = y_values(n, j, p)
        ax.plot(x, y, label='Binomial Distribution')
        x_gauss = np.linspace(np.min(x), np.max(x), 200)
        y_gauss = gaussian(x_gauss)
        ax.plot(x_gauss, y_gauss, 'r--', label='Gaussian')

        
        ax.set_title(f'n={n}, p={p}')
        ax.set_xlabel('X values (normalized)')
        ax.set_ylabel('Y values (normalized)')
        ax.legend()
        ax.grid(True)
        
        # Move to the next subplot
        plot_flag += 1

fig.suptitle('Binomial Distribution vs. Gaussian Approximation', fontsize=16)
plt.tight_layout()
plt.legend()
plt.savefig('question3.png')
plt.show()
