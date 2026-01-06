import numpy as np
import matplotlib.pyplot as plt 

C = 0.08
F= 1000
n = 10
yields = np.linspace(0.0, 0.2, 100)


def bond_price(C, n, r):
    price = F * (sum((C) / (1 + r)**i for i in range(1, n + 1)) \
        + 1 / (1 + r)**(n))
    return price

def plot_bond_prices(F, n):
    prices = [bond_price(C, n, r) for r in yields]
    plt.plot(yields*100, prices)
    plt.title('Bond Prices vs. Yield')
    plt.xlabel('Yield (%)')
    plt.ylabel('Bond Price ($)')
    plt.axhline(y=F, color='black', linestyle='--', label='Par Value')
    plt.grid()
    plt.savefig("bond_price_vs_yield.png", dpi=300, bbox_inches='tight')
    plt.show()
    
plot_bond_prices(F, n)