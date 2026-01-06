import numpy as np
import matplotlib.pyplot as plt
import sympy as sp
# here we will use symbolic python to compute the derivative more easily

# symbols
i = sp.symbols('i', integer=True, positive=True)
r_s, C_s, F_s, m_s, N = sp.symbols('r C F m N', positive=True)
q = 1 + r_s/m_s

# numeric inputs
F = 1000.0
r = 0.06         # annual yield
m = 2            # semiannual
coupon_rates = [0.02, 0.06, 0.12]

# symbolic price and derivative
price_expr = F_s * (sp.summation((C_s/m_s) / q**i, (i, 1, N)) + 1/q**N)
dPdr_expr   = sp.diff(price_expr, r_s)

# turn into numeric callables
P_func    = sp.lambdify((r_s, C_s, F_s, m_s, N), price_expr,  'numpy')
dPdr_func = sp.lambdify((r_s, C_s, F_s, m_s, N), dPdr_expr,   'numpy')

def volatility(F, C, r, T_years, m):
    N_periods = int(round(m * T_years))
    P  = P_func(r, C, F, m, N_periods)
    dP = dPdr_func(r, C, F, m, N_periods)
    return -dP / P

# compute curves
maturities = np.arange(0, 101, 1, dtype=float)
vol_curves = {}
for C in coupon_rates:
    #C = cr * F
    vols = [volatility(F, C, r, T, m) for T in maturities]
    vol_curves[C] = vols

# plot
plt.figure(figsize=(8,5))
for C, vols in vol_curves.items():
    plt.plot(maturities, vols, label=f'Coupon {int(C*100)}%')
plt.xlabel("Time to Maturity (years)")
plt.ylabel("Volatility  V(r) = -(1/P) dP/dr")
plt.legend()
plt.grid(True)
plt.savefig("bond_volatility.png", dpi=300, bbox_inches='tight')
plt.show()