import numpy as np 
import matplotlib.pyplot as plt
import math

def brownian_motion(T, N, M):
    dt = T / N
    # each row is one path in the ensemble
    # each column is one time step
    
    W = np.zeros((M, N + 1))
    dW = np.random.normal(0, 1, (M, N)) * math.sqrt(dt)
    W[:, 1:] = np.cumsum(dW, axis=1)
    return W
def ensemble_standard_deviation(W):
    return np.std(W, axis=0)

def ensemble_mean_value(W):
    return np.mean(W, axis=0)


N = 600
T = 1.0
M = 1000
W = brownian_motion(T, N, M)
std_W = ensemble_standard_deviation(W)
mean_W = ensemble_mean_value(W)
t = np.linspace(0, T, N + 1)

for i in range(10):
    plt.plot(t,W[i,:], alpha=0.6, lw=0.8)
plt.plot(t, std_W, color='g', linestyle='--', label='Std Dev')
plt.plot(t,mean_W, color='b', linestyle='--', label='Mean Value')
plt.xlabel('Time')
plt.ylabel('W(t)')
plt.legend()
plt.savefig('question1.png')
plt.show()
