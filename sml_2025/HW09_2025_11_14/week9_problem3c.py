import numpy as np
import matplotlib.pyplot as plt
from scipy.sparse import diags
from scipy.sparse.linalg import spsolve

# --- Parameters ---
S0 = 100
K = 100
T = 1.0
r = 0.05
sigma = 0.2

# Grid Setup
M = 100
X_max = np.log(S0 * 3)
X_min = np.log(S0 / 3)
dx = (X_max - X_min) / M
X = np.linspace(X_min, X_max, M+1)

# --- UNSTABLE PARAMETERS FROM PART (B) ---
# We use N=50. In explicit code, this exploded.
# In implicit code, this should work perfectly.
N = 50  
dt = T / N

# --- Matrix Coefficients ---
# Derived by rearranging the equation in (c) to: A * V_m = V_{m+1}
drift_term = r - 0.5 * sigma**2
diff_term = sigma**2 / dx**2

# These are the values inside the Matrix A
# Note: The signs are flipped compared to explicit because they are on the LHS
lower_diag  = 0.5 * dt * (drift_term/dx - diff_term) 
main_diag   = 1.0 + dt * (diff_term + r)
upper_diag  = -0.5 * dt * (drift_term/dx + diff_term)

# Construct the Sparse Matrix A
# We solve for interior points 1 to M-1 (size M-1)
diagonals = [
    np.full(M-2, lower_diag),  # Lower diagonal (offsets are -1)
    np.full(M-1, main_diag),   # Main diagonal (offsets are 0)
    np.full(M-2, upper_diag)   # Upper diagonal (offsets are +1)
]
# k=[-1, 0, 1] defines the positions of the diagonals
A = diags(diagonals, offsets=[-1, 0, 1], format='csr')

# Initialization 
# Start at Maturity (T)
V = np.maximum(np.exp(X) - K, 0)

# Implicit Time Stepping Loop 
for t in range(N):
    # 1. Identify the Known Vector (RHS)
    # This is V from the 'future' (time m+1), interior points only
    b = V[1:-1].copy()
    
    # 2. Apply Boundary Conditions
    
    # Time remaining at the step we are solving for (m)
    current_time_remaining = (t + 1) * dt
    
    # Lower BC: V[0] = 0
    # The first equation involves: lower_diag * V[0] + main_diag * V[1] + ...
    # Move lower_diag * V[0] to RHS:
    b[0] -= lower_diag * 0
    
    # Upper BC: V[M] = S_max - K*e^-rt
    S_upper = np.exp(X_max)
    V_upper = S_upper - K * np.exp(-r * current_time_remaining)
    # The last equation involves: ... + main_diag * V[M-1] + upper_diag * V[M]
    # Move upper_diag * V[M] to RHS:
    b[-1] -= upper_diag * V_upper
    
    # 3. Solve the Linear System
    # We are solving A * V_new_interior = b
    V_interior = spsolve(A, b)
    
    # 4. Reassemble the full V vector (Boundary + Interior + Boundary)
    V = np.hstack(([0], V_interior, [V_upper]))

# --- Plotting ---
price_implicit = np.interp(np.log(S0), X, V)
print(f"Implicit Price with N={N}: {price_implicit:.4f}")

plt.figure(figsize=(10, 6))
plt.plot(np.exp(X), V, 'g-', linewidth=2, label=f'Implicit Method (N={N}, Stable!)')
plt.axvline(S0, color='k', linestyle=':', label='Current Price')
plt.xlim(50, 150)
plt.title(f'Implicit Method Stability Test\nEven with Low N={N}, the curve is smooth.')
plt.xlabel('Stock Price S')
plt.ylabel('Option Value V')
plt.legend()
plt.grid(True)
plt.savefig('implicit_fd_stability_test.png')
plt.show()

# ---- d ------

