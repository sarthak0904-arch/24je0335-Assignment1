# Numerical Investigation of Stagnation-Point Boundary-Layer Flow

**Assignment:** Viscous Flow — Assignment 01  
**Student:** Sarthak Yardi  
**Admission No.:** 24JE0335  
**Institute:** IIT (ISM) Dhanbad

## 1. Objective

The objective is to obtain the similarity solution for two-dimensional stagnation-point flow and compare independent numerical approaches for solving the resulting nonlinear boundary-value problem.

## 2. Governing equation

The Hiemenz similarity equation is

\[
f''' + f f'' - (f')^2 + 1 = 0,
\]

with boundary conditions

\[
f(0)=0,\qquad f'(0)=0,\qquad f'(\eta_\infty)=1.
\]

The far-field condition at infinity is approximated numerically by placing the outer boundary at a sufficiently large finite value of \(\eta_\infty\).

## 3. First-order system

Let \(y_1=f\), \(y_2=f'\), and \(y_3=f''\). The equation becomes

\[
y_1'=y_2,\qquad y_2'=y_3,\qquad
y_3'=y_2^2-y_1y_3-1.
\]

The unknown initial wall-shear parameter is \(s=f''(0)\).

## 4. Numerical procedure

### 4.1 Primary MATLAB solution: bisection shooting and RK4

A trial value of \(s\) is selected and the initial-value system is integrated from the wall to the outer boundary using classical fourth-order Runge–Kutta. The terminal velocity is compared with its required value of unity. Bisection updates the trial wall-shear value until the terminal residual is within the specified tolerance.

### 4.2 Direct BVP collocation

The boundary conditions are imposed simultaneously using a collocation-based boundary-value solver. A smooth initial profile is supplied to start the nonlinear iteration.

### 4.3 Newton shooting

The unknown initial shear is corrected using the terminal residual

\[
R(s)=f'(\eta_\infty;s)-1.
\]

A finite-difference approximation to \(R'(s)\) is used in the Newton update.

### 4.4 RK4 with sensitivity

A second shooting implementation uses fixed-step RK4 and integrates the sensitivity of the state with respect to \(s\). This provides the derivative needed by Newton's method from the same numerical trajectory.

## 5. Derived boundary-layer measures

\[
\delta^*=\int_0^{\eta_\infty}(1-f')\,d\eta,
\qquad
\theta=\int_0^{\eta_\infty}f'(1-f')\,d\eta.
\]

The shape factor is \(H=\delta^*/\theta\). The value \(\delta_{99}\) is found by interpolation at \(f'=0.99\).

## 6. Results and discussion

The three Python formulations provide an independent comparison of the wall-shear parameter. The generated `results.csv` file records their calculated values and the derived boundary-layer measures. The reference value for the Hiemenz solution is approximately \(f''(0)=1.23258766\).

### Similarity profiles

![Similarity profiles](../figures/solution_profiles.svg)

### Shooting convergence

![Shooting convergence](../figures/newton_convergence.svg)

### Domain truncation

![Domain truncation](../figures/domain_truncation.svg)

### RK4 refinement

![RK4 refinement](../figures/rk4_refinement.svg)

### Boundary-layer measures

![Boundary-layer measures](../figures/boundary_layer_measures.svg)

### Flow configuration

![Flow schematic](../figures/stagnation_flow_schematic.svg)

## 7. Conclusion

The stagnation-point similarity problem is solved using bisection shooting with RK4 as the primary MATLAB procedure, and checked using direct BVP collocation and two Python shooting implementations. The generated figures and numerical table provide checks on solution profiles, finite-domain selection, and RK4 step-size sensitivity.

## References

1. H. Schlichting and K. Gersten, *Boundary-Layer Theory*, Springer.
2. F. M. White, *Viscous Fluid Flow*, McGraw-Hill.
3. F. M. Falkner and S. W. Skan, “Some approximate solutions of the boundary layer equations,” *Philosophical Magazine*.
