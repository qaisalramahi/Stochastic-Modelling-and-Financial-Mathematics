# Euler-Maruyama Method for SDEs
import numpy as np
import matplotlib.pyplot as plt

def euler_maruyama(mu, sigma, S0, T, N, dW):
    dt = T / N
    S = np.zeros(N + 1)
    S[0] = S0
    increments = 1 + mu * dt + sigma * dW
    S[1:] = S0 * np.cumprod(increments)
    return S

def exact_solution(mu, sigma, S0, T, N, W):
    t = np.linspace(0, T, N + 1)
    S = S0 * np.exp((mu - 0.5 * sigma**2) * t + sigma * W)
    return S

# Parameters
mu = 1.5
sigma = 0.8
S0 = 1
T = 1
N = 1000 # Number of time steps
dt = T / N
dW = np.random.normal(0, np.sqrt(dt), N)
W = np.insert(np.cumsum(dW), 0, 0)  # Brownian motion

# Simulate the SDE
S = euler_maruyama(mu, sigma, S0, T, N, dW)
exact = exact_solution(mu, sigma, S0, T, N, W)
# Time vector
t = np.linspace(0, T, N + 1)
# Plot the results
plt.figure(figsize=(10, 6))
plt.plot(t, S, label='Euler-Maruyama Simulation', color='blue')
plt.plot(t, exact, label='Exact Solution', color='red', linestyle='--')
plt.title('Euler-Maruyama Method for SDE')
plt.xlabel('Time')
plt.ylabel('S(t)')
plt.legend()
plt.grid()
plt.tight_layout()
plt.savefig('euler_maruyama_sde.png')
plt.show()

# --------b and c-----------

# Slope on a log-log scale gives p and q

N_values = np.unique(np.logspace(2, 4, 100, dtype=int))

M = 1000  
strong_error = []
weak_error = []

dt_values = [T / N for N in N_values]

for N in N_values:
    dt = T / N
    errors_strong = []
    SN_values = []
    ST_values = []
    for _ in range(M):
        dW = np.random.normal(0, np.sqrt(dt), N)
        W = np.insert(np.cumsum(dW), 0, 0)
        
        SN = euler_maruyama(mu, sigma, S0, T, N, dW)
        ST = exact_solution(mu, sigma, S0, T, N, W)

        errors_strong.append(abs(SN[-1] - ST[-1]))
        SN_values.append(SN[-1])
        ST_values.append(ST[-1])

    strong_error.append(np.mean(errors_strong))
    weak_error.append(abs(np.mean(SN_values) - np.mean(ST_values)))
    
# estimate slopes (orders)
dt_values = np.array([T/N for N in N_values])
p, _ = np.polyfit(np.log(dt_values), np.log(strong_error), 1)
q, _ = np.polyfit(np.log(dt_values), np.log(weak_error), 1)

plt.loglog(dt_values, strong_error, label=f'Strong order ≈ {abs(p):.2f}')
plt.loglog(dt_values, weak_error, label=f'Weak order ≈ {abs(q):.2f}')
# so strong order gave p = 0.52 and q = 0.90 when I ran it
# from research theoretical value is p=0.5 and q=1.0 which is close
plt.xlabel('Δt'); plt.ylabel('Error')
plt.legend(); plt.grid(); plt.savefig('error_convergence.png'); plt.show()
