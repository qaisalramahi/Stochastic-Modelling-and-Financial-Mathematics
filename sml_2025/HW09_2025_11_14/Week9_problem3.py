import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm

# --- 1. Parameters ---
S0 = 100      # Current Stock Price
K = 100       # Strike Price
T = 1.0       # Time to Maturity
r = 0.05      # Risk-free rate
sigma = 0.2   # Volatility

# Analytical Black-Scholes for Comparison
def black_scholes_call(S, K, T, r, sigma):
    d1 = (np.log(S / K) + (r + 0.5 * sigma ** 2) * T) / (sigma * np.sqrt(T))
    d2 = d1 - sigma * np.sqrt(T)
    return S * norm.cdf(d1) - K * np.exp(-r * T) * norm.cdf(d2)

analytical_price = black_scholes_call(S0, K, T, r, sigma)
print(f"Analytical Black-Scholes Price: {analytical_price:.4f}")

# --- 2. Grid Setup ---
M = 100       # Number of space steps
N_stable = 2000 # Number of time steps (High to ensure stability for Part A)

# Space grid (Log prices)
X_max = np.log(S0 * 3) 
X_min = np.log(S0 / 3)
dx = (X_max - X_min) / M
X = np.linspace(X_min, X_max, M+1)

# Time grid
dt = T / N_stable

# Coefficients for Explicit Scheme
# V_n^{m-1} = A*V_{n-1}^m + B*V_n^m + C*V_{n+1}^m
# Note: The formula in the image calculates derivatives at time m (known future)
# to find m-1 (unknown past).
a = (dt * sigma**2) / (2 * dx**2) - (dt * (r - 0.5*sigma**2)) / (2 * dx)
b = 1 - (dt * sigma**2) / (dx**2) - r * dt
c = (dt * sigma**2) / (2 * dx**2) + (dt * (r - 0.5*sigma**2)) / (2 * dx)


V = np.maximum(np.exp(X) - K, 0) # Terminal condition at T


for t in range(N_stable):
    V_new = np.zeros_like(V)
    
    # Interior points
    V_new[1:-1] = a * V[0:-2] + b * V[1:-1] + c * V[2:]
    
    # Boundary Conditions
    current_time_from_expiry = (t + 1) * dt # We are moving backwards
    

    # LOWER BOUNDARY CONDITION (S -> 0, or x -> -infinity)

    # Discussion: 
    # If the stock price drops to near zero, a Call option becomes worthless
    # because the chance of it finishing above Strike K is negligible.
    # Mathematically: Lim(S->0) of Call(S, t) = 0.
    # Implementation: We hardcode the first grid point to 0.
    V_new[0] = 0 
    
    # UPPER BOUNDARY CONDITION (S -> infinity, or x -> infinity)

    # Discussion:
    # If the stock price is very high (Deep In-The-Money), the option behaves 
    # almost exactly like the stock itself, minus the strike price to be paid later.
    # We must discount the strike price K by e^(-r * time_remaining) because
    # the payment happens at expiration, not now.
    # Mathematically: Lim(S->inf) Call(S, t) = S - K * e^(-r * tau).
    # Implementation: We use the current max stock price on our grid (exp(X_max)).
    V_new[-1] = np.exp(X_max) - K * np.exp(-r * current_time_from_expiry) # Upper bound
    
    V = V_new

# Interpolate to find price at exact S0
price_explicit = np.interp(np.log(S0), X, V)
print(f"Explicit FD Price (Stable): {price_explicit:.4f}")

# -------b-------


# --- Part (b) Unstable Simulation ---
N_unstable = 50  # Too few time steps for the given dx
dt_unstable = T / N_unstable

# Recalculate coefficients for unstable case
b_unstable = 1 - (dt_unstable * sigma**2) / (dx**2) - r * dt_unstable
print(f"Stability Check: Coefficient 'b' is {b_unstable:.4f} (Unstable if < 0)")

V_unstable = np.maximum(np.exp(X) - K, 0)

for t in range(N_unstable):
    V_new = np.zeros_like(V_unstable)
    
    # Interior points (Explicit formula)
    
    a_u = (dt_unstable * sigma**2) / (2 * dx**2) - (dt_unstable * (r - 0.5*sigma**2)) / (2 * dx)
    c_u = (dt_unstable * sigma**2) / (2 * dx**2) + (dt_unstable * (r - 0.5*sigma**2)) / (2 * dx)
    
    V_new[1:-1] = a_u * V_unstable[0:-2] + b_unstable * V_unstable[1:-1] + c_u * V_unstable[2:]
    
    # Boundary Conditions
    current_time = (t + 1) * dt_unstable
    V_new[0] = 0
    V_new[-1] = np.exp(X_max) - K * np.exp(-r * current_time)
    
    V_unstable = V_new

# Plotting comparison
plt.figure(figsize=(10, 6))
plt.plot(np.exp(X), V, 'b-', label=f'Stable Explicit (N={N_stable})')
plt.plot(np.exp(X), V_unstable, 'r--', label=f'Unstable Explicit (N={N_unstable})')
plt.axvline(S0, color='k', linestyle=':', label='Current Price')
plt.xlim(50, 150)
plt.ylim(-10, 60)
plt.title('Explicit Method: Stability vs Instability')
plt.xlabel('Stock Price S')
plt.ylabel('Option Price V')
plt.legend()
plt.grid(True)
plt.savefig('explicit_fd_stability_comparison.png')
plt.show()