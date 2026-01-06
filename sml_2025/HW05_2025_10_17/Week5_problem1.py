import numpy as np 
import matplotlib.pyplot as plt

def payoff(S,K):
    return np.maximum(S-K,0)

def binomial_tree(payoff,n,rp,sigma,S,K,T):
    dt = T/n
    u = np.exp(sigma * np.sqrt(dt))
    d = 1/u
    p = (np.exp(rp*dt) - d) / (u - d)
    if p < 0 or p > 1:
        raise ValueError("Arbitrage exists")
    j= np.arange(n+1)
    S_T = S * (u**j) * (d**(n-j))
    C = payoff(S_T,K)
    # C is the option value at maturity^
    
    # Initialize asset prices at maturity
    # since index j increments by 1 for each up move
    # then we exclude the first component using slicing
    # since for downs it is only j then we exclude the last
    # component using slicing
    for i in range(n):
        C= np.exp(-rp*dt) * (p*C[1:] + (1-p)*C[:-1])
        
    return C[0]

def black_scholes(S,K,rp,sigma,T):
    from scipy.stats import norm
    x = (np.log(S/K) + (rp + 0.5*sigma**2)*T) / (sigma * np.sqrt(T))
    C = S * norm.cdf(x) - K * np.exp(-rp*T) * norm.cdf((x - sigma * np.sqrt(T)))
    return C

plt.figure(figsize=(10,6))
# hi irfan if you wanna run the code please reduce this range
n_values = np.arange(10, 3000)
bs_errors = []
S = 1
K = 1.2
sigma = 0.5
rp = 0.03
T = 1

for n in n_values:
    C_bs = black_scholes(S, K, rp, sigma, T)
    C_bt = binomial_tree(payoff, n, rp, sigma, S, K, T)
    bs_errors.append(np.abs(C_bs - C_bt))
    
# Calculate the log of n and the log of the errors
log_n = np.log(n_values)
log_err = np.log(bs_errors)

fit_coeffs = np.polyfit(log_n, log_err, 1)
slope = fit_coeffs[0]

fit_line = np.exp(fit_coeffs[1]) * (n_values ** slope)

print(f"The slope of the line is: {slope:.4f}")
print(f"This means the error scales with n to the power of {slope:.4f}")
plt.loglog(n_values, bs_errors, markersize=3, label='Binomial Tree Error')

# Plot the best-fit line
plt.loglog(n_values, fit_line, 'r--', label=f'Fit: Error ∝ n^{slope:.2f}')

plt.xlabel('Number of Steps (n) (log scale)')
plt.ylabel('Error (log scale)')
plt.title('Convergence of Binomial Tree to Black-Scholes')
plt.grid(True, which="both")
plt.legend() 
#plt.savefig("question1.png")
plt.show()




print("Last BS Value:", C_bs) 
print("Last BT Value:", C_bt) # Indeed it is approximately 0.1410