import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import minimize_scalar


F = 1000          # Par Value
c = 0.10          # Coupon Rate (10%)
n0 = 30           # Original maturity in years
t_horizon = 10    # Investment horizon in years
m = 1             # Compounding periods per year (annually)


def calculate_horizon_price(r, F, c, n0, t_horizon):

    n_remaining = n0 - t_horizon
    coupon_payment = F * c

    # Component 1: Future Value of received coupons (reinvested at yield r)
    # This is the future value of an ordinary annuity.
    
    fv_coupons = coupon_payment * ((1 + r)**t_horizon - 1) / r

    # Component 2: Price of the remaining bond at the horizon date
    # This is the present value of the remaining cash flows, calculated at year t_horizon.
    pv_remaining_coupons = sum([coupon_payment / (1 + r)**i for i in range(1, n_remaining + 1)])
    pv_remaining_face = F / (1 + r)**n_remaining
    price_remaining_bond = pv_remaining_coupons + pv_remaining_face
    
    return fv_coupons + price_remaining_bond


yields = np.linspace(0.02, 0.20, 200) # X-axis: range of potential yields
horizon_prices = [calculate_horizon_price(r, F, c, n0, t_horizon) for r in yields] # Y-axis

plt.figure(figsize=(10, 6))
plt.plot(yields, horizon_prices, label='Horizon Price')

# --- 4. Find the Minimum Numerically ---
# We use minimize_scalar with the 'brent' method to find the minimum
# We provide a bracket (0.05, 0.15) where we expect the minimum to be.
# The lambda function is used to pass the fixed bond parameters to our function.
result = minimize_scalar(lambda r: calculate_horizon_price(r, F, c, n0, t_horizon),
                         bracket=(0.05, 0.15), method='Brent')

min_yield = result.x
min_price = result.fun

print(f"Numerical Minimization Results:")
print(f"  Yield that minimizes price: {min_yield:.4f} ({min_yield*100:.2f}%)")
print(f"  Minimum horizon price: ${min_price:.2f}")


plt.plot(min_yield, min_price, 'ro', label=f'Minimum at {min_yield*100:.2f}%')
plt.title(f'Horizon Price of a {c*100:.0f}% {n0}-Year Bond after {t_horizon} Years', fontsize=14)
plt.xlabel('Market Yield (r)', fontsize=12)
plt.ylabel('Total Horizon Price ($)', fontsize=12)
plt.gca().xaxis.set_major_formatter(plt.FuncFormatter(lambda val, pos: f'{val*100:.0f}%'))
plt.legend()
plt.grid(True)
plt.show()