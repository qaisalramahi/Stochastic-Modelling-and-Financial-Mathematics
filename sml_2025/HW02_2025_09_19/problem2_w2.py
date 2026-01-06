import numpy as np
import matplotlib.pyplot as plt 

r = 0.06
F = 1000
n = np.arange(1, 31)
m = 2
coupon_rates = [0.02, 0.06, 0.12]

def bond_price(C, m, n, r):
    price = F * (sum((C/m) / (1 + r/m)**i for i in range(1, m*n + 1)) \
        + 1 / (1 + r/m)**(m*n))
    return price

def plot_bond_prices(r, F, n, m):
    for C in coupon_rates:
        prices = [bond_price(C, m, i, r) for i in n]
        plt.plot(n, prices, label=f'Coupon Rate: {C*100:.2f}%')
    plt.title('Bond Prices vs. Time to Maturity')
    plt.xlabel('Time to Maturity (Years)')
    plt.ylabel('Bond Price ($)')
    plt.legend()
    plt.axhline(y=F, color='black', linestyle='--', label='Par Value')
    plt.grid()
    plt.savefig("bond_prices.png", dpi=300, bbox_inches='tight')
    plt.show()

plot_bond_prices(r, F, n, m)