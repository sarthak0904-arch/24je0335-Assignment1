import numpy as np
from scipy.integrate import solve_bvp

def _rhs(eta, y):
    f, fp, fpp = y
    return np.vstack((fp, fpp, fp**2 - f*fpp - 1.0))

def _bc(left, right):
    return np.array([left[0], left[1], right[1] - 1.0])

def solve_direct(eta_end=7.0, points=90, tol=2e-8):
    eta = np.linspace(0.0, eta_end, points)
    guess = np.vstack((np.log(np.cosh(eta)), np.tanh(eta), 1/np.cosh(eta)**2))
    result = solve_bvp(_rhs, _bc, eta, guess, tol=tol, max_nodes=20000)
    if not result.success:
        raise RuntimeError(result.message)
    return {"eta": result.x, "f": result.y[0], "fp": result.y[1],
            "fpp": result.y[2], "wall_shear": float(result.y[2, 0])}
