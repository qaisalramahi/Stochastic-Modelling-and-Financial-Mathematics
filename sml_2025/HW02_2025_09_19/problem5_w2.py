import numpy as np
import matplotlib.pyplot as plt

F= 1000
c = 0.08
n = 15
m = 2
interest_rates = [0.06, 0.08, 0.10]

def bond_price(F,c, m, n, r):
    N = int(round(m * n))
    price = F * (sum((c/m) / (1 + r/m)**i for i in range(1, N + 1)) \
        + 1 / (1 + r/m)**N)
    return price

def forward_value(initial_price, m, r, tau):
    #h = n - tau
    forward_val = initial_price* (1 + r/m)**(m * tau)
    return forward_val

tau_values = np.arange(0, 15.5, 0.5)
years_to_maturity = n - tau_values
plt.figure(figsize=(9, 5.5))
for r in interest_rates:
    # single initial price for the full 15 years
    p_initial = bond_price(F,c, m, n, r)
    forward_values = [forward_value(p_initial, m, r, tau) for tau in tau_values]
    plt.plot(years_to_maturity, forward_values, label=f"r = {r}")

plt.title("Forward Values of the Bond")
plt.xlabel("Remaining Maturity (Years)")
plt.ylabel("Forward Value")
plt.gca().invert_xaxis()
plt.legend()
plt.grid()
plt.show()

