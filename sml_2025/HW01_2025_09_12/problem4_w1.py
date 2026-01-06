import numpy as np
from scipy.optimize import brentq

def investment(P,C,n):
    f = lambda r: P - sum(C[j-1]/(1+r)**j for j in range(1,n+1))
    irr = brentq(f, 0.0, 5.0)
    return irr
    
c= 120 * np.arange(42,52)
investment_value = investment(50000, c, 10)
print(f"The investment's IRR is: {investment_value*100:.2f}%")