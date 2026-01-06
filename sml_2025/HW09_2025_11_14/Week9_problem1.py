import numpy as np 
import matplotlib.pyplot as plt

# Exponential Ornstein-Uhlenbeck Process

def eou_process(mu, c , sigma, X0, T, N, M):
    dt = T / N
    X = np.zeros((M, N+1))
    X[:, 0] = X0
    dW = np.random.normal(0, np.sqrt(dt), size=(M,N))
    for i in range(1, N+1):
        # after discretization step
        X_prev = X[:, i - 1]
        X[:, i] = X_prev + mu * (1 - c * np.log(X_prev)) * X_prev * dt \
          + sigma * X_prev * dW[:, i - 1]
    return X
# plotting empirical mean and std

# when c is 0.0
T = 4.0
N = 1000
M = 10000
mu = 0.5
c1 = 0.0
sigma = 0.2
X0 = 1.0

# when c is 0.9
c2 = 0.9

X_1 = eou_process(mu, c1, sigma, X0, T, N, M)
X_2 = eou_process(mu, c2, sigma, X0, T, N, M)
t = np.linspace(0, T, N+1)
mean_X1 = np.mean(X_1, axis=0)
std_X1 = np.std(X_1, axis=0)
mean_X2 = np.mean(X_2, axis=0)
std_X2 = np.std(X_2, axis=0)
plt.figure(figsize=(12, 5))
plt.subplot(1, 2, 1)
# plotting results
for k in range(10):
    plt.plot(t, X_1[k, :], color='gray', alpha=0.4, lw=0.8)
# B. Plot Mean and Std
plt.plot(t, mean_X1, label='Empirical Mean', color='blue', lw=2)
plt.fill_between(t, mean_X1 - std_X1, mean_X1 + std_X1, color='blue', alpha=0.2, label='Mean +/- 1 Std Dev')

plt.title(f'Exponential OU Process (c={c1})')
plt.xlabel('Time')
plt.ylabel('X(t)')
plt.legend(loc='upper left')

# Plot 2: c = 0.9
plt.subplot(1, 2, 2)

for k in range(10):
    plt.plot(t, X_2[k, :], color='gray', alpha=0.4, lw=0.8)
# Plot Mean and Std
plt.plot(t, mean_X2, label='Empirical Mean', color='orange', lw=2)
plt.fill_between(t, mean_X2 - std_X2, mean_X2 + std_X2, color='orange', alpha=0.2, label='Mean +/- 1 Std Dev')

plt.title(f'Exponential OU Process (c={c2})')
plt.xlabel('Time')
plt.ylabel('X(t)')
plt.legend(loc='upper left')

plt.tight_layout()
plt.savefig('eou_process_comparison.png')
plt.show()

# when c = 0 it is just normal geometric brownian motion
# what happens when c increases?
# As c increases, the mean reversion effect becomes stronger, leading to a more stable process around the long-term mean.

# please note irfan that 1b is after question 2 in the pdf for it
