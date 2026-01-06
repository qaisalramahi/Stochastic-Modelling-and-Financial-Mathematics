import numpy as np
import matplotlib.pyplot as plt
# Wanted to add a flag for American/European options and put/call options
# so modified the original function to include that 

def binomial_tree(n, rp, sigma, S, K, T, option_type="call", american=False):
    dt = T / n
    u = np.exp(sigma * np.sqrt(dt))
    d = 1 / u
    p = (np.exp(rp * dt) - d) / (u - d)
    if not (0 < p < 1):
        raise ValueError("Arbitrage exists")

    j = np.arange(n + 1)
    S_T = S * (u ** j) * (d ** (n - j))

    # terminal payoffs
    if option_type == "call":
        C = np.maximum(S_T - K, 0)
    else:  # put
        C = np.maximum(K - S_T, 0)

    # backward induction
    for i in range(n):
        S_T = S_T[:-1] / d  # move one step back in stock price tree (n-1)
        continuation = np.exp(-rp * dt) * (p * C[1:] + (1 - p) * C[:-1])
        if american:
            # check if early exercise is better
            if option_type == "call":
                exercise = np.maximum(S_T - K, 0)
            else:
                exercise = np.maximum(K - S_T, 0)
            C = np.maximum(continuation, exercise)
        else:
            C = continuation

    return C[0]

S = 1
rp = 0.02
sigma = 0.3
T = 1
n = 200

K_values = np.linspace(0.5, 1.5, 50)
euro_put = [binomial_tree(n, rp, sigma, S, K, T, option_type="put", american=False) for K in K_values]
amer_put = [binomial_tree(n, rp, sigma, S, K, T, option_type="put", american=True) for K in K_values]

plt.plot(K_values, euro_put, label="European Put", lw=2)
plt.plot(K_values, amer_put, label="American Put", lw=2)
plt.xlabel("Strike Price K")
plt.ylabel("Option Price")
plt.legend()
plt.title("European vs American Put Prices")
plt.show()

# therefore american put is always more valuable than European put
