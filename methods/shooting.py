import numpy as np
from scipy.integrate import solve_ivp

def _rhs(_, y):
    f, fp, fpp = y
    return (fp, fpp, fp*fp - f*fpp - 1.0)

def _integrate(s, eta_end):
    sol = solve_ivp(_rhs, (0.0, eta_end), (0.0, 0.0, s),
                    rtol=2e-10, atol=2e-12)
    if not sol.success:
        raise RuntimeError(sol.message)
    return sol

def solve_shooting(eta_end=7.0, initial_s=1.15, tol=2e-9, max_iter=20):
    s = float(initial_s)
    history = []
    for k in range(1, max_iter + 1):
        base = _integrate(s, eta_end)
        ds = 1e-5
        shifted = _integrate(s + ds, eta_end)
        residual = float(base.y[1, -1] - 1.0)
        derivative = float((shifted.y[1, -1] - base.y[1, -1]) / ds)
        history.append((k, s, residual))
        if abs(residual) < tol:
            break
        if abs(derivative) < 1e-12:
            raise RuntimeError("Newton derivative became too small.")
        s -= residual / derivative
    else:
        raise RuntimeError("Newton shooting did not converge.")
    return {"eta": base.t, "f": base.y[0], "fp": base.y[1],
            "fpp": base.y[2], "wall_shear": s, "history": history}
