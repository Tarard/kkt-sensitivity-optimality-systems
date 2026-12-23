# Numerical checks and separating example

All values below were generated from deterministic synthetic experiments. They do not prove the theorems. Reproduce them with the scripts in [experiments](experiments/README.md).

## 1. Nonlinear path: multipoint locality

For the exponential chain of the manuscript, the 81-node calculations give fitted natural-log decay exponents of approximately 0.90024, 0.90005 and 0.90103 for orders 1, 2 and 3. The length is the minimum path connecting the input and output nodes, not the number of inputs. These fits are empirical and are not the certified exponent of the theorem.

The 41-node directional Taylor calculation uses a fixed random perturbation scaled by 0.1. The error is measured against a separately solved nonlinear system.

| Taylor order | Maximum absolute error |
|---:|---:|
| 1 | 1.37736e-4 |
| 2 | 8.51444e-7 |
| 3 | 3.78207e-9 |
| 4 | 9.29656e-11 |
| 5 | 1.28585e-13 |
| 6 | 1.16643e-14 |

The last values are near numerical precision. Truncating the inverse to graph radius 20 gives derivative errors of 2.77e-9, 3.30e-10, 7.30e-11 and 2.22e-11 for orders one through four.

## 2. Binding versus nonbinding branches

The 101-node exponential chain has one inequality x_s≥0. At p=0 both branches have the same primal point and zero multiplier. Their inverse responses differ by a rank-one update. For an input terminal repeated at the output node j, the marked Steiner length is |j−s|.

| Distance to switch | First-order jump | Second-order jump | Third-order jump |
|---:|---:|---:|---:|
| 0 | 3.107e-1 | 1.356e-2 | 2.070e-3 |
| 1 | 4.817e-2 | 5.849e-3 | 8.196e-4 |
| 2 | 7.469e-3 | 1.238e-3 | 1.038e-4 |
| 4 | 1.796e-4 | 3.471e-5 | 1.227e-6 |
| 8 | 1.04e-7 | 2.06e-8 | 5.10e-10 |

The fitted exponents over distances one to eight are 1.864, 1.810 and 2.052. Independent finite differences of the two smooth extensions agree with the first three derivative formulas to about 3.5e-10 in maximum absolute error in this experiment. The fits are not a certificate for both branch matrices. They illustrate marked locality, not differentiability at the interface.

## 3. Binary trees: why row summability is strictly stronger

Consider the complete binary tree of depth h with adjacency A_h, and K_h=μI−A_h, where 2√2<μ<3. For any vector, the inequality 2|x_parent x_child|≤(1/√2)x_parent²+√2 x_child² applied to oriented edges implies ||A_h||_2≤2√2. Therefore ||K_h||_2≤μ+2√2 and ||K_h^(-1)||_2≤1/(μ−2√2), uniformly in h. Theorem 3.3 of the manuscript applies to the residual

$$
F(x,p)=K_h x+\gamma(\exp(x)-1-x)-p
$$

with componentwise exponential and base point x=p=0.

Nevertheless the inverse root row sum diverges. To see this, write the root response at depth l as x_l. Its interior recurrence is μx_l−x_(l−1)−2x_(l+1)=0, with virtual boundary x_(h+1)=0 and root equation μx_0−2x_1=1. Put r_±=(μ±√(μ²−8))/4. Then

$$
x_l=\frac{r_-}{1-(r_-/r_+)^{h+2}}
\left(r_-^l-(r_-/r_+)^{h+1}r_+^l\right).
$$

This follows by substitution in the recurrence and the two boundary equations. Since 2r_->1 for μ<3, the sum on the leaf shell obeys

$$
2^h x_h\ge r_-(1-r_-/r_+)(2r_-)^h\longrightarrow\infty.
$$

K_h is symmetric, so the root column and root row coincide. All entries of its inverse are nonnegative by the convergent adjacency Neumann series. Thus even the *unweighted* inverse row sum is unbounded, despite uniform Euclidean conditioning. No uniform weighted row-sum bound can hold for this family.

The experiment sets μ=2.85, γ=0.01, R=1 and q=4. It uses the sufficient common exponent b≈0.000474774. The weighted Euclidean jet norms below use one, two and three fixed terminals.

| Depth | Nodes | Root row sum | Weighted norm, order 1 | Order 2 | Order 3 |
|---:|---:|---:|---:|---:|---:|
| 3 | 15 | 2.043 | 0.9013 | 0.002632 | 0.0001694 |
| 7 | 255 | 7.108 | 1.4155 | 0.010224 | 0.001633 |
| 10 | 2,047 | 15.339 | 1.6351 | 0.015317 | 0.002627 |
| 13 | 16,383 | 31.467 | 1.7727 | 0.018918 | 0.003265 |

The proof of row divergence is analytic. The finite computations illustrate the distinction; they are not evidence of an optimal exponent.

## 4. Other KKT perspectives

| Check | Result |
|---|---|
| Recursive elimination on 41-node path | Maximum reconstruction error 2.22e-16 |
| Finite-range inverse polynomial at k=80 | Operator error 0.05618, below the computed bound up to floating-point tolerance |
| Spectral compression | Truncated SVD attains the predicted worst-case and mean-square errors |
| Scalar noisy nonlinear inverse, 200,000 samples | Linear RMSE 0.004725; quadratic RMSE 0.0001684 |
| Dual quotient | Two valid multipliers yield the same optimum; stationarity-only reconstruction with zero multipliers violates constraints |
| Gaussian rate-distortion example | Target distortion 0.25740, measured distortion 0.25715, rate 3.7848 bits |
| Two-dimensional QP atlas | 101 parameter samples, four valid active sets, maximum stationarity residual 2.22e-16 |

No speed benchmark or real robot experiment is claimed. The additional directions use classical mathematics and are reference experiments, not a fully general upgraded KKT solver.
