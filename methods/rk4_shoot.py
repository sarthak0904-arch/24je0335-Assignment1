import numpy as np

def _augmented_rhs(z):
    f, fp, fpp, a, b, c = z
    return np.array([fp, fpp, fp*fp - f*fpp - 1.0,
                     b, c, 2.0*fp*b - fpp*a - f*c])

def _integrate(s, eta_end, step):
    n = int(round(eta_end / step))
    h = eta_end / n
    eta = np.linspace(0.0, eta_end, n + 1)
    state = np.empty((6, n + 1))
    state[:, 0] = [0.0, 0.0, s, 0.0, 0.0, 1.0]
    for i in range(n):
        y = state[:, i]
        k1 = _augmented_rhs(y)
        k2 = _augmented_rhs(y + 0.5*h*k1)
        k3 = _augmented_rhs(y + 0.5*h*k2)
        k4 = _augmented_rhs(y + h*k3)
        state[:, i+1] = y + h*(k1 + 2*k2 + 2*k3 + k4)/6.0
    return eta, state

def solve_rk4(eta_end=7.0, step=0.01, initial_s=1.15, tol=2e-10):
    s = float(initial_s)
    history = []
    for k in range(1, 25):
        eta, z = _integrate(s, eta_end, step)
        residual = float(z[1, -1] - 1.0)
        derivative = float(z[4, -1])
        history.append((k, s, residual))
        if abs(residual) < tol:
            break
        if abs(derivative) < 1e-12:
            raise RuntimeError("Sensitivity derivative became too small.")
        s -= residual / derivative
    else:
        raise RuntimeError("RK4 shooting did not converge.")
    return {"eta": eta, "f": z[0], "fp": z[1], "fpp": z[2],
            "wall_shear": s, "history": history, "step": step}

def integral_properties(eta, fp):
    delta_star = float(np.trapezoid(1.0 - fp, eta))
    theta = float(np.trapezoid(fp*(1.0 - fp), eta))
    idx = int(np.searchsorted(fp, 0.99))
    if idx == 0 or idx >= len(eta):
        delta99 = float("nan")
    else:
        delta99 = float(np.interp(0.99, fp[idx-1:idx+1], eta[idx-1:idx+1]))
    return {"delta_99": delta99, "displacement_thickness": delta_star,
            "momentum_thickness": theta, "shape_factor": delta_star/theta}
