import timeit

import numpy as np
from scipy.optimize import brentq


N = 300
C = 120.0 * np.arange(10, N+10)  # C1..C_N
P = 15000.0

j = np.arange(1, len(C)+1)

def f(r):
    return -P + np.dot(C, (1.0 + r)**(-j))

def Df(r):
    return -np.dot(j*C, (1.0 + r)**(-j-1))

def investment(P,C,n):
    f = lambda r: P - sum(C[j-1]/(1+r)**j for j in range(1,n+1))
    irr = brentq(f, 0.0, 5.0)
    return irr
    
c= 120 * np.arange(42,52)
investment_value = investment(50000, c, 10)
print(f"The investment's IRR is: {investment_value*100:.2f}%")

def newton(f,Df,x0,epsilon,max_iter):
    xn = x0
    for n in range(0,max_iter):
        fxn = f(xn)
        if abs(fxn) < epsilon:
            print('Found solution after',n,'iterations.')
            return xn
        Dfxn = Df(xn)
        xn = xn - fxn/Dfxn
    return None

def secant(f, x0, x1, N):
    for _ in range(N):
        fx0, fx1 = f(x0), f(x1)
        if fx1 == fx0: return None
        x2 = x1 - fx1*(x1 - x0)/(fx1 - fx0)
        if abs(f(x2)) == 0: return x2
        x0, x1 = x1, x2
    return x2

def bisection(f,a,b,N):
    
    if f(a)*f(b) >= 0:
        print("Bisection method fails.")
        return None
    a_n = a
    b_n = b
    for n in range(1,N+1):
        m_n = (a_n + b_n)/2
        f_m_n = f(m_n)
        if f(a_n)*f_m_n < 0:
            a_n = a_n
            b_n = m_n
        elif f(b_n)*f_m_n < 0:
            a_n = m_n
            b_n = b_n
        elif f_m_n == 0:
            print("Found exact solution.")
            return m_n
        else:
            print("Bisection method fails.")
            return None
    return (a_n + b_n)/2

t = timeit.Timer("newton(f,Df,1,1e-10,100)",
                 "from __main__ import newton,f,Df")
print(f"Newton's method: {t.timeit(number=1000):.2f} s")
t = timeit.Timer("secant(f,0,2,300)",
                 "from __main__ import secant,f")
print(f"Secant method:   {t.timeit(number=1000):.2f} s")
t = timeit.Timer("bisection(f,0,2,300)",
                 "from __main__ import bisection,f")
print(f"Bisection method:{t.timeit(number=1000):.2f} s")