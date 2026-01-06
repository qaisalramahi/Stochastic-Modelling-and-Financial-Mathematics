import numpy as np
import matplotlib.pyplot as plt

# ------------------------ a -------------------
def geometric_ensemble_brownian_motion(S0, mu, sigma, T, N, M):
    dt = T / N 
    dW = np.random.normal(0, 1, (M, N)) * np.sqrt(dt)
    increments = np.exp((mu - 0.5 * sigma**2) * dt + sigma * dW)
    S = np.zeros((M, N + 1))
    S[:, 0] = S0
    S[:, 1:] = S0 * np.cumprod(increments, axis=1)
    return S

def ensemble_standard_deviation(S):
    return np.std(S, axis=0)

def ensemble_mean_value(S):
    return np.mean(S, axis=0)

N = 600
T = 1.0
M = 1000
sigma = 0.4
mu = 0.7
t = np.linspace(0, T, N + 1)
W = geometric_ensemble_brownian_motion(1, mu, sigma, T, N, M)
std_W = ensemble_standard_deviation(W)
mean_W = ensemble_mean_value(W)

for i in range(6):
    plt.plot(t, W[i, :], alpha=0.6, lw=0.8)
plt.plot(t, std_W, color='g', linestyle='--', label='Std Dev')
plt.plot(t, mean_W, color='b', linestyle='--', label='Mean Value')
plt.xlabel('Time')
plt.ylabel('S(t)')
plt.legend()
plt.savefig('question2a.png')
plt.show()

# ------------------------ b -------------------

# binomial model underlying geometric brownian motion
def binomial_ensemble_brownian_motion(T,N, r, sigma,M):
    dt = T / N
    u = np.exp(sigma * np.sqrt(dt))
    d = np.exp(-sigma * np.sqrt(dt))
    p = (np.exp(r * dt) - d) / (u - d)
    
    S = np.zeros((M, N + 1))
    S[:, 0] = 1  # initial stock price
    X = np.random.binomial(1, p, (M, N))  # M paths of N steps
    moves = np.where(X == 1, u ,d) # if X == 1, move up, else move down
    S[:, 1:] = S[:, [0]] * np.cumprod(moves, axis=1)
    return S

N = 600
T = 1.0
M = 1000
sigma = 0.4
r = 0.7
W = binomial_ensemble_brownian_motion(T, N, r, sigma, M)
std_W = ensemble_standard_deviation(W)
mean_W = ensemble_mean_value(W)
t = np.linspace(0, T, N + 1)
for i in range(6):
    plt.plot(t, W[i, :], alpha=0.6, lw=0.8)
plt.plot(t, std_W, color='g', linestyle='--', label='Std Dev')
plt.plot(t, mean_W, color='b', linestyle='--', label='Mean Value')
plt.xlabel('Time')
plt.ylabel('S(t)')
plt.legend()
plt.savefig('question2b.png')
plt.show()


# ------------------------ c -------------------
# plot in same figure

N = 600
T = 1.0
M = 1000
sigma = 0.4
mu = 0.7
r = 0.7
t = np.linspace(0, T, N + 1)
W_geo = geometric_ensemble_brownian_motion(1, mu, sigma, T, N, M)
W_binom = binomial_ensemble_brownian_motion(T, N, r, sigma, M)
std_W_geo = ensemble_standard_deviation(W_geo)
mean_W_geo = ensemble_mean_value(W_geo)
std_W_binom = ensemble_standard_deviation(W_binom)
mean_W_binom = ensemble_mean_value(W_binom)

for i in range(6):
    plt.plot(t, W_geo[i, :], alpha=0.6, lw=0.8, label='Geometric BM' if i == 0 else "")
    plt.plot(t, W_binom[i, :], alpha=0.6, lw=0.8, label='Binomial BM' if i == 0 else "")
plt.plot(t, std_W_geo, color='g', linestyle='--', label='Std Dev Geometric BM')
plt.plot(t, mean_W_geo, color='b', linestyle='--', label='Mean Value Geometric BM')
plt.plot(t, std_W_binom, color='orange', linestyle='--', label='Std Dev Binomial BM')
plt.plot(t, mean_W_binom, color='red', linestyle='--', label='Mean Value Binomial BM')
plt.xlabel('Time')
plt.ylabel('S(t)')
plt.legend()
plt.savefig('question2c.png')
plt.show()


