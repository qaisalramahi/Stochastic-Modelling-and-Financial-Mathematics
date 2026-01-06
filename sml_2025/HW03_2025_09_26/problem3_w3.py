# Essentially to get that shape we want a call from 
# k= 50 to k=70 (slope from 0 to +1)
# then we want to subtract 2 calls from k=70 to k=90 (slope from +1 to -1)
# then we want to add a call from k=90 onwards (slope from -1 to 0)

import numpy as np
import matplotlib.pyplot as plt

def euro_call(S_T,k):
    return np.maximum(S_T - k, 0)

def euro_put(S_T,k):
    return np.maximum(k - S_T, 0)

S_T = np.arange(30, 110)

def butterfly_spread(S_T, k1, k2, k3):
    return euro_call(S_T, k1) - 2*euro_call(S_T, k2) + euro_call(S_T, k3)
k1, k2, k3 = 50, 70, 90
payoff = butterfly_spread(S_T, k1, k2, k3)
# plotting
plt.figure(figsize=(10,5))
plt.plot(S_T, payoff, label='Butterfly Spread', color='purple')
plt.title('Butterfly Spread Payoff')
plt.xlabel('Stock Price at Expiration (S_T)')
plt.ylabel('Payoff')
plt.axvline(x=k1, color='grey', linestyle='--', label='Strike Price k1')
plt.axvline(x=k2, color='grey', linestyle='--', label='Strike Price k2')
plt.axvline(x=k3, color='grey', linestyle='--', label='Strike Price k3')
plt.legend()
plt.grid()
plt.show()
