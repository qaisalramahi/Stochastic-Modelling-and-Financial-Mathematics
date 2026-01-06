import numpy as np 
import matplotlib.pyplot as plt

# ------------------------ a -------------------

def brownian_motion(T, N):
    dt = T / N
    # each row is one path in the ensemble
    # each column is one time step
    
    W = np.zeros(N + 1)
    dW = np.random.normal(0, 1, N) * np.sqrt(dt)
    W[1:] = np.cumsum(dW)
    return W

def ito_integral_cumulative(W):
    dW = np.diff(W)
    I = np.zeros(N+1)
    I[1:] = np.cumsum(W[:-1] * dW)
    return I

def strat_integral_cumulative(W):
    dW = np.diff(W)
    mid = 0.5 * (W[:-1] + W[1:])
    I = np.zeros(N+1)
    I[1:] = np.cumsum(mid * dW)
    return I

# one realization
T, N = 1.0, 600
W = brownian_motion(T, N)
t = np.linspace(0, T, N+1)
I_t = ito_integral_cumulative(W)
S_t = strat_integral_cumulative(W)
D = S_t - I_t
theory = 0.5 * t  # theoretical difference S(t) - I(t

# optional analytic checks for X(t)=W(t):
# = 0.5*(W**2 - t)   # Ito: 0.5(W_t^2 - t)
# S_analytic = 0.5*(W**2)       # Stratonovich: 0.5 W_t^2}

plt.plot(t, W, label='W(t)')
plt.plot(t, I_t, label='Itô integral I(t)')
plt.plot(t, S_t, label='Stratonovich integral S(t)')
#plt.plot(t, I_analytic, '--', label='Itô analytic ½(W²−t)')
#plt.plot(t, S_analytic, '--', label='Stratonovich analytic ½W²')
plt.xlabel('t')
plt.ylabel('value')
plt.grid(True) 
plt.legend()
plt.tight_layout()
plt.savefig('question4.png')
plt.show()

plt.plot(t, D, label='S(t) - I(t)')
plt.plot(t, theory, '--', label='0.5 t (theory)')
plt.xlabel('t'); plt.ylabel('difference'); plt.grid(True); plt.legend()
plt.tight_layout(); plt.show()

print("Final values at T=1:",
      "\n  Ito numeric     =", I_t[-1],
      "\n  Strat numeric   =", S_t[-1],
      "\n  Difference S-I  =", D[-1],)

# At t=T, we should have S(T) - I(T) = 0.5 D = 0.5
# which when calculated shows it was 0.5152623614751822 which is accurate with
# the theoretical value. Given that the 
# Stratonovich integral is always 0.5*T larger than the Itô integral for X(t)=W(t),