import numpy as np
import matplotlib.pyplot as plt
from scipy.sparse import diags
from scipy.sparse.linalg import spsolve
from scipy.stats import norm

# --- 1. Analytical Solution (The "Truth") ---
def black_scholes_call(S, K, T, r, sigma):
    d1 = (np.log(S / K) + (r + 0.5 * sigma ** 2) * T) / (sigma * np.sqrt(T))
    d2 = d1 - sigma * np.sqrt(T)
    return S * norm.cdf(d1) - K * np.exp(-r * T) * norm.cdf(d2)

# Parameters
S0 = 100
K = 100
T = 1.0
r = 0.05
sigma = 0.2
exact_price = black_scholes_call(S0, K, T, r, sigma)
print(f"Exact Analytical Price: {exact_price:.5f}")

# --- 2. The Solver Function ---
def run_implicit_simulation(N_steps):
    # Constraint from problem: Same number of meshpoints in t and X
    M_space = N_steps 
    
    # Grid Setup
    # We keep the width fixed so dx changes as M changes
    X_max = np.log(S0 * 3)
    X_min = np.log(S0 / 3)
    dx = (X_max - X_min) / M_space
    X = np.linspace(X_min, X_max, M_space+1)
    
    dt = T / N_steps
    
    # Matrix Coefficients (Same as Part C)
    drift = r - 0.5 * sigma**2
    diff = sigma**2 / dx**2
    
    lower = 0.5 * dt * (drift/dx - diff)
    main  = 1.0 + dt * (diff + r)
    upper = -0.5 * dt * (drift/dx + diff)
    
    # Build Sparse Matrix
    diagonals = [np.full(M_space-2, lower), np.full(M_space-1, main), np.full(M_space-2, upper)]
    A = diags(diagonals, offsets=[-1, 0, 1], format='csr')
    
    # Initialize at T
    V = np.maximum(np.exp(X) - K, 0)
    
    # Time Loop
    for t in range(N_steps):
        b = V[1:-1].copy()
        
        # Boundary Conditions
        curr_time = (t + 1) * dt
        
        # Lower BC (V=0)
        b[0] -= lower * 0
        
        # Upper BC (Call Option Deep ITM)
        S_upper = np.exp(X_max)
        V_upper = S_upper - K * np.exp(-r * curr_time)
        b[-1] -= upper * V_upper
        
        V_inner = spsolve(A, b)
        V = np.hstack(([0], V_inner, [V_upper]))
        
    # Interpolate result at S0
    return np.interp(np.log(S0), X, V)

# --- 3. Convergence Study Loop ---
# We verify convergence by doubling the grid size repeatedly
mesh_sizes = [100, 200, 400, 800, 1600, 3200]
errors = []

print("\nChecking Convergence...")
for N in mesh_sizes:
    price_numerical = run_implicit_simulation(N)
    error = abs(price_numerical - exact_price)
    errors.append(error)
    print(f"N={N:3d}, Price={price_numerical:.5f}, Error={error:.5f}")

# --- 4. Plotting the Order ---
plt.figure(figsize=(8, 6))

# Plot the actual errors
plt.loglog(mesh_sizes, errors, 'bo-', linewidth=2, label='Implicit Method Error')

# Plot Reference Lines for Order 1 and Order 2
# To make them look right, we anchor them to the first error point
start_error = errors[0]
start_N = mesh_sizes[0]

# 1. Take the Log of both N and Error
log_N = np.log(mesh_sizes)
log_Error = np.log(errors)

# 2. Perform Linear Regression (Fit a degree 1 polynomial, i.e., a line)
# returns [slope, intercept]
slope, intercept = np.polyfit(log_N, log_Error, 1)

print(f"Calculated Slope (p): {slope:.4f}")
print(f"Order of Convergence: {-slope:.4f}")

# As you increase N, the first order error takes over
