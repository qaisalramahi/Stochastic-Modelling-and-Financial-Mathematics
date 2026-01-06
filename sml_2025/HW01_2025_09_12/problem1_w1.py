import numpy as np
import timeit

r = 0.01
C = 120 * np.arange(500,1200) 
x = 1/(1+r)

# for loop implementation
def pv_explicit_loop(C, r):
    pv = 0
    for j in range(1, len(C) + 1):
        pv += C[j-1] / (1 + r) ** j
    return pv

# vectorized implementation
def pv_vectorized(C, x):
    cash_flows = np.array(C)
    discount_factors = x ** np.arange(1, len(C) + 1)
    pv = np.dot(cash_flows, discount_factors)
    return pv

# using numpy's polyval
def pv_polyval(C, x):
    coeffs = np.append(C[::-1], 0) 
    pv = np.polyval(coeffs, x)
    return pv

# Horner's method implementation
def horner(coeffs, x):
    accum = 0
    for c in reversed(coeffs):
        accum = (accum + c) * x
    return accum

present_value_loop = pv_explicit_loop(C, r)
present_value_vectorized = pv_vectorized(C, x)
present_value_polyval = pv_polyval(C, x)
present_value_horner = horner(C, x)

print("Present Value (Loop):       ", f"$ {present_value_loop}")
print("Present Value (Vectorized): ", f"$ {present_value_vectorized}")
print("Present Value (Polyval):    ", f"$ {present_value_polyval}")
print("Present Value (Horner):     ", f"$ {present_value_horner}")

t = timeit.Timer('pv_explicit_loop(C,r)', 'from __main__ import pv_explicit_loop,C,r')
print(f"Loop:    {t.timeit(number=1000):.2f} s")

t = timeit.Timer('pv_vectorized(C,x)', 'from __main__ import pv_vectorized,C,x')
print(f"Vectorized:      {t.timeit(number=1000):.2f} s")

t = timeit.Timer('pv_polyval(C,x)', 'from __main__ import pv_polyval,C,x')
print(f"Polyval:     {t.timeit(number=1000):.2f} s")

t = timeit.Timer('horner(C,x)', 'from __main__ import horner,C,x')
print(f"Horner's scheme:     {t.timeit(number=1000):.2f} s")







