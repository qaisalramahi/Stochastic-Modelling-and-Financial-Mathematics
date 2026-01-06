import numpy as np

def simulate_exit_times(M=10000, dt=5e-4, Tmax=10.0):
    N = int(Tmax / dt)
    # Brownian increments: shape (N, M)
    dW = np.random.normal(0, np.sqrt(dt), (N, M))
    # Brownian paths
    W = np.cumsum(dW, axis=0)
    # first time |W_t| >= 1
    crossed = np.abs(W) >= 1
    # for each path, index of first crossing
    first_idx = crossed.argmax(axis=0)  # 0 if never crosses
    ever_crossed = crossed.any(axis=0)

    # initialize all times as NaN
    tau = np.full(M, np.nan)
    # for paths that crossed, convert index to time
    tau[ever_crossed] = (first_idx[ever_crossed] + 1) * dt
    # drop paths that never crossed (if any)
    tau = tau[~np.isnan(tau)]

    mean_tau = tau.mean()
    var_tau = tau.var(ddof=1)
    return mean_tau, var_tau, tau

mean_tau, var_tau, _ = simulate_exit_times()
print("Estimated E[tau] =", mean_tau)
print("Estimated Var[tau] =", var_tau)

# from research literature, E[tau] = 1 and Var[tau] = 2/3

# results i got from running the simulation:
# Estimated E[tau] = 1.0237879
# Estimated Var[tau] = 0.698949950608651
