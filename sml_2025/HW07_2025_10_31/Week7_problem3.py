import numpy as np
import matplotlib.pyplot as plt

def black_scholes(S,K,rp,sigma,T):
    from scipy.stats import norm
    x = (np.log(S/K) + (rp + 0.5*sigma**2)*T) / (sigma * np.sqrt(T))
    C_bs = S * norm.cdf(x) - K * np.exp(-rp*T) * norm.cdf((x - sigma * np.sqrt(T)))
    return C_bs

# varying stock price 

S = np.linspace(50, 150, 200)
C_S = black_scholes(S, 100, 0.05, 0.2, 1)

# varying interest rate

r = np.linspace(0, 0.1, 200)
C_r = black_scholes(100, 100, r, 0.2, 1)

# varying volatility
sigma = np.linspace(0.05, 0.6, 200)
C_sigma = black_scholes(100, 100, 0.05, sigma, 1)

plt.figure(figsize=(15, 4))

# (a) C vs S
plt.subplot(1, 3, 1)
plt.plot(S, C_S, 'b')
plt.title('Call Price vs Stock Price')
plt.xlabel('Stock Price S')
plt.ylabel('Call Price C')

# As stock price increases, the call option becomes more valuable
# because the likelihood of exercising the option profitably increases.
# below K, the option is not exercised and has 0 value.

# (b) C vs r
plt.subplot(1, 3, 2)
plt.plot(r, C_r, 'g')
plt.title('Call Price vs Interest Rate')
plt.xlabel('Interest Rate r')

# Higher interest rates decrease the present value of the strike price,
# making the option more valuable.

# (c) C vs σ
plt.subplot(1, 3, 3)
plt.plot(sigma, C_sigma, 'r')
plt.title('Call Price vs Volatility')
plt.xlabel('Volatility σ')

# Greater volatility means greater uncertainty 
# leading to higher option prices due to increased potential for profit.

plt.tight_layout()
plt.savefig('Question3.png')
plt.show()

