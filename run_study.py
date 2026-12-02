import csv
from methods.direct_bvp import solve_direct
from methods.shooting import solve_shooting
from methods.rk4_shoot import solve_rk4, integral_properties

REFERENCE = 1.23258766
ETA_END = 7.0

def main():
    direct = solve_direct(ETA_END)
    shooting = solve_shooting(ETA_END)
    rk = solve_rk4(ETA_END)
    props = integral_properties(rk["eta"], rk["fp"])
    rows = [
        ("Direct BVP f''(0)", direct["wall_shear"]),
        ("IVP Newton f''(0)", shooting["wall_shear"]),
        ("RK4 sensitivity f''(0)", rk["wall_shear"]),
        ("Reference f''(0)", REFERENCE),
    ] + list(props.items())
    with open("results.csv", "w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["quantity", "value"])
        writer.writerows(rows)
    print("Wall-shear comparison")
    for name, value in rows:
        print(f"{name:30s} {value:.10f}")
    print("Results written to results.csv")

if __name__ == "__main__":
    main()
