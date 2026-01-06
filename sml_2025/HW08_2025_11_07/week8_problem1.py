import numpy as np
import matplotlib.pyplot as plt
def euler_maruyama(mu, sigma, S0, T, N, dW):
    dt = T / N
    S = np.zeros(N + 1)
    S[0] = S0
    increments = 1 + mu * dt + sigma * dW
    S[1:] = S0 * np.cumprod(increments)
    return S

def f_exact_solution(t_n, x_n):
    return (1+t_n)**2 * np.cos(x_n)

def simulate_F(mu, sigma, X, dW, T, N):
    dt = T / N
    t = np.linspace(0, T, N+1)

    F = np.zeros(N+1)
    F[0] = f_exact_solution(t[0], X[0])    # initial condition

    for n in range(N):
        tn = t[n]
        Xn = X[n]

        # A(X,t) drift term from Ito formula
        A = (
            2*(1+tn)*np.cos(Xn)
            - (1+tn)**2 * np.sin(Xn) * (mu*Xn)
            - 0.5*(1+tn)**2 * np.cos(Xn) * (sigma**2 * Xn**2)
        )

        # B(X,t) diffusion term
        B = -(1+tn)**2 * np.sin(Xn) * (sigma * Xn)

        F[n+1] = F[n] + A*dt + B*dW[n]

    return F

T = 1
N = 1000 # Number of time steps
dt = T / N
dW = np.random.normal(0, np.sqrt(dt), N)
mu=0.5
sigma=3
# comparing the two methods for one path

X = euler_maruyama(mu, sigma, S0=1, T=T, N=N, dW=dW)

F = simulate_F(mu, sigma, X, dW, T, N)

# Time vector
t = np.linspace(0, T, N + 1)
# Plot the results
plt.figure(figsize=(10, 6))
plt.plot(t, F, label='Simulated F(X,t)', color='blue')
plt.plot(t, f_exact_solution(t, X), label='Exact F(X,t)', color='red')
plt.title('Simulation of F(X,t) using Euler-Maruyama SDE solution')
plt.xlabel('Time')
plt.ylabel('F(X,t)')
plt.legend()
plt.savefig('euler_maruyama_vs_exact_solution.png')
plt.show()