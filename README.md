# Assignment 01 — Stagnation-Point Boundary Layer

**Student:** Sarthak Yardi  
**Admission No.:** 24JE0335  
**Institute:** IIT (ISM) Dhanbad

This repository contains an independently prepared numerical study of the Hiemenz stagnation-point boundary-layer similarity equation. The computational workflow follows the standard shooting and Runge–Kutta procedure, with additional numerical checks for comparison.

## Governing problem

Solve

\[
f''' + f f'' - (f')^2 + 1 = 0
\]

subject to

\[
f(0)=0,\qquad f'(0)=0,\qquad f'(\eta_\infty)=1.
\]

The numerical far-field boundary is placed at \(\eta_\infty=6\) for the MATLAB submission. The Python verification scripts use \(\eta_\infty=7\).

## Methods

1. **Primary MATLAB calculation:** bisection shooting for the unknown wall value \(f''(0)\), with classical fourth-order Runge–Kutta integration.
2. **Direct BVP verification:** collocation solution of the boundary-value problem.
3. **IVP shooting verification:** Newton correction of the initial wall-shear parameter.
4. **RK4 sensitivity verification:** fixed-step RK4 integration with the shooting sensitivity equations.

## Repository layout

- StagnationPointFlow.m — primary MATLAB implementation.
- methods/ — Python numerical solvers.
- run_study.py — runs the verification calculations and prints results.
- generate_figures.py — produces comparison and convergence plots in PNG and SVG formats.
- build_report.py — creates REPORT.pdf from the generated results and figures.
- report/report.md — written technical report.
- results.csv — generated numerical values.
- figures/ — generated plots and flow schematic.

## Reproduce the work

Install Python 3.10 or newer and the packages listed in requirements.txt, then run:

    pip install -r requirements.txt
    python run_study.py
    python generate_figures.py
    python build_report.py

Run StagnationPointFlow in MATLAB to execute the primary shooting calculation.

The GitHub Actions workflow can also be started manually from the Actions tab to regenerate the figures, CSV file and PDF report.

## Numerical reference

For the Hiemenz stagnation-point problem, the wall-shear parameter is approximately

\[
f''(0)\approx 1.23258766.
\]

The scripts calculate the values used in the report rather than relying on a copied results table.