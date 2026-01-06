import numpy as np
from scipy.special import comb

# should return the price of an option at Time T=0
# j is number of ups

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

def formula_in_class(payoff,n,rp,sigma,S,K,T):
    dt = T/n
    u = np.exp(sigma * np.sqrt(dt))
    d = 1/u
    p = (np.exp(rp*dt) - d) / (u - d)
    if p < 0 or p > 1:
        raise ValueError("Arbitrage exists")
    j = np.arange(n+1)
    S_T = S * (u**j) * (d**(n-j))
    binom = comb(n,j)
    C0 = np.exp(-rp * T) * np.sum(
        binom * (p ** j) * ((1 - p) ** (n - j)) * payoff(S_T, K)
    )

    return C0



payoff(1,0.7)

bt_answer = binomial_tree(payoff,1000,0.02,0.5,1,0.7,1)
closed_form_answer = formula_in_class(payoff,1000,0.02,0.5,1,0.7,1)
print(bt_answer)
print(closed_form_answer)
print(np.isclose(bt_answer, closed_form_answer))
# tiny difference due to floating point arithmetic
