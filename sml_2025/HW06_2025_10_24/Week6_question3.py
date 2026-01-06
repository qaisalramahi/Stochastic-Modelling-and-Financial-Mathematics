import numpy as np 
import matplotlib.pyplot as plt 

K = 0.8
T = 1
r = 0.3
S0 = 1
sigma = 0.7

def black_scholes(S,K,rp,sigma,T):
    from scipy.stats import norm
    x = (np.log(S/K) + (rp + 0.5*sigma**2)*T) / (sigma * np.sqrt(T))
    C_bs = S * norm.cdf(x) - K * np.exp(-rp*T) * norm.cdf((x - sigma * np.sqrt(T)))
    return C_bs

def simulate_ST(S0,r,sigma,T,M):
    Z = np.random.normal(0,1,M)
    ST = S0 * np.exp((r-0.5*sigma**2)* T + sigma * np.sqrt(T) * Z)
    return ST

def gbm_monte_carlo_estimator(S0,K,r,sigma,T,M):
    ST = simulate_ST(S0,r,sigma,T,M)
    f = np.maximum(ST-K,0) * np.exp(-r*T)
    return f.mean()

M_values = np.logspace(2,6,30,dtype = int)
errors = []

C_bs = black_scholes(S0,K,r,sigma,T)

for M in M_values:
    C_hat = gbm_monte_carlo_estimator(S0, K, r, sigma,T, M)
    err = abs(C_hat - C_bs)
    errors.append(err)

plt.loglog(M_values, errors, 'o-')
plt.xlabel('Number of samples (M)')
plt.ylabel('Absolute error |C_MC - C_BS|')
plt.title('Monte Carlo Convergence')

log_M = np.log(M_values)
log_errors = np.log(errors)

# polyfit returns [slope, intercept]
slope, intercept = np.polyfit(log_M, log_errors, 1)

print("\n--- Convergence Analysis ---")
print(f"Calculated Convergence Rate (Slope): {-1 * slope:.4f}")
print(f"Theoretical Convergence Rate (-Slope): 0.5000") # from research
print("----------------------------\n")

print(f"Mean Monte Carlo Price: {C_hat:.4f}") # 0.4747 ~ 0.5

# Plot the simulation error
plt.loglog(M_values, errors, 'o-', label='Monte Carlo Error |C_MC - C_BS|', markersize=5)

# Calculate a constant C for the reference line
# We use the calculated slope to create a fit line for comparison
fit_line = np.exp(intercept) * (M_values ** slope)

plt.loglog(M_values, fit_line, 'g-', 
           label=f'Calculated Fit (Slope={slope:.4f})')

# theoretical value 
reference_line = (errors[0] * (M_values[0]**0.5)) / np.sqrt(M_values)
plt.loglog(M_values, reference_line, 'r--', label='Theoretical Line (Slope=-0.5)')

plt.grid(True, which="both", ls="--", linewidth=0.5)
plt.legend()
plt.show()
