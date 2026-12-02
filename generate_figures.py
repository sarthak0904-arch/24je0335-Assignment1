from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from methods.direct_bvp import solve_direct
from methods.shooting import solve_shooting
from methods.rk4_shoot import solve_rk4, integral_properties

OUT = Path("figures")
OUT.mkdir(exist_ok=True)
END = 7.0
REF = 1.23258766

def save(name):
    plt.tight_layout()
    plt.savefig(OUT/name, dpi=220, bbox_inches="tight")
    plt.savefig(OUT/(Path(name).stem + ".svg"), bbox_inches="tight")
    plt.close()

def main():
    bvp, ivp, rk = solve_direct(END), solve_shooting(END), solve_rk4(END)
    props = integral_properties(rk["eta"], rk["fp"])
    fig, axes = plt.subplots(1, 3, figsize=(13, 4))
    for ax, key, label in zip(axes, ("f", "fp", "fpp"),
                              (r"$f(\eta)$", r"$f'(\eta)$", r"$f''(\eta)$")):
        ax.plot(bvp["eta"], bvp[key], label="Direct BVP", lw=2)
        ax.plot(ivp["eta"], ivp[key], "--", label="IVP shooting")
        ax.plot(rk["eta"], rk[key], ":", label="RK4 sensitivity", lw=2)
        ax.set_xlabel(r"$\eta$")
        ax.set_ylabel(label)
        ax.grid(alpha=.25)
        ax.legend(fontsize=8)
    fig.suptitle("Stagnation-point similarity profiles")
    save("solution_profiles.png")

    plt.figure(figsize=(6.2, 4.2))
    for data, label, marker in ((ivp, "IVP shooting", "o"), (rk, "RK4 sensitivity", "s")):
        hist = data["history"]
        plt.semilogy([x[0] for x in hist], [abs(x[2]) for x in hist],
                     marker+"-", label=label)
    plt.xlabel("Newton iteration")
    plt.ylabel(r"$|f'(\eta_\infty)-1|$")
    plt.title("Shooting residual convergence")
    plt.grid(True, which="both", alpha=.25)
    plt.legend()
    save("newton_convergence.png")

    ends = np.array([3.5, 4.0, 4.5, 5.0, 6.0, 7.0, 8.0, 9.0])
    vals = [solve_direct(float(x))["wall_shear"] for x in ends]
    plt.figure(figsize=(6.2, 4.2))
    plt.plot(ends, vals, "o-")
    plt.axhline(REF, linestyle="--", label="reference")
    plt.xlabel(r"$\eta_\infty$")
    plt.ylabel(r"$f''(0)$")
    plt.title("Finite-domain truncation")
    plt.grid(alpha=.25)
    plt.legend()
    save("domain_truncation.png")

    steps = np.array([.08, .04, .02, .01, .005])
    estimates = [solve_rk4(END, step=float(h))["wall_shear"] for h in steps]
    errors = np.maximum(np.abs(np.array(estimates)-estimates[-1]), 1e-14)
    plt.figure(figsize=(6.2, 4.2))
    plt.loglog(steps, errors, "o-", label="computed difference")
    plt.loglog(steps, errors[1]*(steps/steps[1])**4, "--", label=r"$O(h^4)$ guide")
    plt.gca().invert_xaxis()
    plt.xlabel("RK4 step size")
    plt.ylabel(r"Difference in $f''(0)$")
    plt.title("RK4 step refinement")
    plt.grid(True, which="both", alpha=.25)
    plt.legend()
    save("rk4_refinement.png")

    plt.figure(figsize=(6.5, 4.2))
    labels = [r"$\delta_{99}$", r"$\delta^*$", r"$\theta$", "H"]
    vals = [props["delta_99"], props["displacement_thickness"],
            props["momentum_thickness"], props["shape_factor"]]
    plt.bar(labels, vals)
    plt.ylabel("Dimensionless value")
    plt.title("Boundary-layer integral measures")
    plt.grid(axis="y", alpha=.25)
    save("boundary_layer_measures.png")

    x = np.linspace(-4, 4, 25)
    y = np.linspace(.1, 4, 18)
    X, Y = np.meshgrid(x, y)
    U, V = .75*X, -.75*Y
    plt.figure(figsize=(7, 4))
    plt.streamplot(X, Y, U, V, density=1.1)
    plt.axhline(0, color="black", lw=3)
    plt.scatter([0], [0], zorder=5)
    plt.text(-3.7, .25, "Wall")
    plt.text(.15, .35, "Stagnation point")
    plt.xlabel("x")
    plt.ylabel("y")
    plt.title("Idealized stagnation-point flow")
    plt.xlim(-4, 4)
    plt.ylim(0, 4)
    plt.gca().set_aspect("equal")
    save("stagnation_flow_schematic.png")
    print("Generated figures.")

if __name__ == "__main__":
    main()
