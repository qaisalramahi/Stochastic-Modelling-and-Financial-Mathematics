from scipy.optimize import brentq
C = 0.1
m= 2
n=10 


def ytm(C, m, n): 
    f = lambda r: 0.75 \
        - sum((C/m) / (1 + r/m)**i for i in range(1, m*n + 1)) \
        - 1 / (1 + r/m)**(m*n)
    irr = brentq(f, 1e-10, 5.0)  # bracket in annual terms
    return irr

ytm_value = ytm(C,m,n)
print(f"The bond's YTM is: {ytm_value*100:.2f}%")