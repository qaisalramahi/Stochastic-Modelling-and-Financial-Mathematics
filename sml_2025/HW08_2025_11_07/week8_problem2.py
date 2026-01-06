# implied volatility is when the black scholes price equals the market price

# Nvidia case study
# calls that expire 16 Jan 2026

import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import brentq
from scipy.stats import norm

def bs_call_price(S, K, r, T, sigma):
    d1 = (np.log(S / K) + (r + 0.5 * sigma**2) * T) / (sigma * np.sqrt(T))
    d2 = d1 - sigma * np.sqrt(T)
    return S * norm.cdf(d1) - K * np.exp(-r * T) * norm.cdf(d2)

def implied_vol_call(C_market, S, K, r, T):
    f = lambda sigma: bs_call_price(S, K, r, T, sigma) - C_market
    return brentq(f, 1e-12, 10.0)   

S0 = 186.86
T  = 64/365    # 64 days to expiry
r  = 0.05     # 5% annual risk-free rate

# k = [
#     162, 164, 165, 166, 167, 168, 169, 170,
#     171, 172, 173, 174, 175, 176, 177, 178,
#     179, 180, 181, 182, 183, 184, 185, 186
# ]

# c_market = [
#     31.14, 29.01, 28.40, 26.36, 26.78, 25.15, 25.30, 25.32,
#     24.95, 24.35, 23.50, 22.20, 21.65, 21.25, 20.90, 20.50,
#     19.85, 19.08, 18.49, 17.80, 17.10, 16.45, 16.32, 15.85
# ]

c_market = np.array([31.14, 29.01, 28.4 , 26.36, 26.78, 25.15, 25.3 , 25.32, 24.95,
       24.35, 23.5 , 22.2 , 21.65, 21.25, 20.9 , 20.5 , 19.85, 19.08,
       18.49, 17.8 , 17.1 , 16.45, 16.32, 15.85, 15.3 , 14.88, 14.27,
       13.9 , 13.2 , 12.6 , 12.4 , 11.8 , 11.69,  9.8 ,  8.05,  6.75,
        6.  ,  6.05,  5.71,  5.51,  5.1 ,  5.1 ,  4.84,  4.75,  4.55,
        4.3 ,  4.2 ,  4.  ,  3.85,  3.65,  3.55,  3.4 ,  3.23,  2.97,
        2.44])

k = np.array([162, 164, 165, 166, 167, 168, 169, 170, 171, 172, 173, 174, 175,
       176, 177, 178, 179, 180, 181, 182, 183, 184, 185, 186, 187, 188,
       189, 190, 191, 192, 193, 194, 195, 200, 205, 210, 212, 213, 214,
       215, 216, 217, 218, 219, 220, 221, 222, 223, 224, 225, 226, 227,
       228, 230, 235])

implied_vols = []
for K, C_mkt in zip(k, c_market):
    iv = implied_vol_call(C_mkt, S0, K, r, T)
    implied_vols.append(iv)

# Plot
plt.figure(figsize=(10, 6))
plt.plot(k, implied_vols, label='Implied Volatility')
plt.axvline(S0, color='red', linestyle='--', label='Spot Price S₀')
plt.title('Implied Volatility Smirk for NVIDIA Call Options')
plt.xlabel('Strike Price (K)')
plt.ylabel('Implied Volatility')
plt.legend()
plt.grid(True)
plt.savefig('nvidia_implied_volatility_smirk.png')
plt.show()
