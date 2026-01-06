import numpy as np 
import matplotlib.pyplot as plt

def euro_call(S_T,k):
    return np.maximum(S_T - k, 0)

def euro_put(S_T,k):
    return np.maximum(k - S_T, 0)

S_T = np.linspace(0,200,1000)
k = 100

plt.figure(figsize=(10,5))
plt.plot(S_T, euro_call(S_T,k), label='European Call Option', color='blue')
plt.plot(S_T, euro_put(S_T,k), label='European Put Option', color='red')
plt.title('European Call and Put Option Payoffs')
plt.xlabel('Stock Price at Expiration (S_T)')
plt.ylabel('Option Payoff')
plt.axvline(x=k, color='grey', linestyle='--', label='Strike Price (K)')
plt.legend()
plt.grid()
plt.show()