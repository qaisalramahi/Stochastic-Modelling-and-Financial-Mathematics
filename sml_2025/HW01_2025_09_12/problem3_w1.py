import numpy as np

def amortization_schedule(P,r,m,n):
    c = P * (r/m) / (1 - (1 + r/m)**(-m*n))
    r_eff = (1 + r/m)**m - 1 # effective annual rate
    print(f"Fixed payment each month: {c:.2f}")
    print(f"Effective annual rate: {r_eff*100:.2f}%\n")
    
    total_interest = 0.0
    balance = P
    for k in range(1, m*n + 1):
     # how much goes to interest 
        interest = balance * (r/m)
    # how much goes to the principal 
        principal = c - interest
    # remaining balance 
        balance -= principal
        
        total_interest += interest
        print(f"Payment {k}: Total={c:.2f}, Interest={interest:.2f}, Principal={principal:.2f}, Balance={balance:.2f}")
    
    print("\nSummary:")
    print(f"Total paid over {n} years: {c*m*n:,.2f}")
    print(f"Total interest paid:       {total_interest:,.2f}")
        
amortization_schedule(500000, 0.02, 12, 20)