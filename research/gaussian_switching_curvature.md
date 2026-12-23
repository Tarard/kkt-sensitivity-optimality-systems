# Research note: constraint-switching curvature of noisy optimality maps

**2026-12-23 · AI-assisted preliminary derivation · not independently reviewed**

This note extends the single-switch discussion in [MANUSCRIPT.md](../MANUSCRIPT.md), Sections 4, 8 and 11. It studies a simple failure case: all classical second derivatives of a piecewise-affine optimal solution vanish in the interiors of its critical regions, but finite-scale uncertainty reveals nonzero curvature at their interfaces. The goal is to make the missing information explicit, not to introduce another optimality certificate or claim a new general KKT theory.

## 1. Setting and failure case

Let \(H=H^\top\succ0\) and let \(C=\{x:Gx\le b\}\) be a fixed nonempty closed polyhedron. For a full-dimensional cost parameter \(p\in\mathbb R^n\), define

\[
x^\star(p)=\arg\min_{x\in C}\left\{\tfrac12x^\top Hx-p^\top x\right\}.
\]

The solution exists and is unique for every \(p\). It is continuous, globally Lipschitz with constant \(1/\lambda_{\min}(H)\) in Euclidean norm (subtract the two variational inequalities and use strong monotonicity), and piecewise affine on a finite polyhedral subdivision. On each cell its Jacobian \(Q\) is symmetric: \(x^\star\) is the gradient of the convex conjugate of \(\frac12 x^\top Hx+\delta_C(x)\). Equivalently, on cells with independent active constraints this follows directly by KKT elimination.

The scalar case \(H=1,\ x\le0\) gives \(x^\star(p)=\min(p,0)\), whose classical second derivative is zero except at zero where it does not exist. Replacing the two branches by their second-order Taylor expansions cannot reproduce the actual response under noise at zero.

For a prescribed positive definite covariance \(\Sigma\), define the Gaussian-smoothed **optimizer map**

\[
m_\Sigma(p)=\mathbb E[x^\star(p+\varepsilon)],\quad
\varepsilon\sim\mathcal N(0,\Sigma).
\]

It is smooth by convolution with the Gaussian kernel. This is a statistical response object, not the optimizer of the expected objective. The assumptions here are important: the cost parameter is additive, the feasible set is fixed, and the objective is strongly convex. The conclusions do not automatically hold for a discontinuous, nonunique, degenerate nonlinear optimality map.

## 2. A single switching constraint: exact local representation

Assume a neighborhood contains just the two valid branches \(A\) and \(A\cup\{j\}\), where the active rows \(G_A\) are independent and the new normal \(a^\top=G_j\) is independent of them. Write \(\beta=b_j\). With the empty-set convention \(Q=H^{-1}\),

\[
Q=H^{-1}-H^{-1}G_A^\top(G_AH^{-1}G_A^\top)^{-1}G_AH^{-1}.
\]

The equality-constrained solution \(x_0(p)\) is affine with derivative \(Q\). Set \(w=Qa\), \(s=a^\top Qa>0\), \(r(p)=a^\top x_0(p)-\beta\). From stationarity with an additional multiplier \(\lambda_j\), solve the equality-constrained system for the other variables:

\[
x=x_0-w\lambda_j,\qquad a^\top x-\beta=r-s\lambda_j.
\]

Complementarity gives \(\lambda_j=(r)_+/s\) and consequently

\[
g(p)=x_0(p)-\frac{w}{s}(r(p))_+.
\]

This is exact wherever the two branches are valid; no neural network or learned approximation is involved. If there are no other constraints that can switch, it is globally exact. The expression can otherwise be extended algebraically to all \(p\) for the purpose of the local smoothing approximation.

Let \(\nu^2=w^\top\Sigma w>0\). Since \(\nabla r=w\), Gaussian integration gives

\[
\mathbb E[g(p+\varepsilon)]
=x_0(p)-\frac{w}{s}\left[\nu\phi(r/\nu)+r\Phi(r/\nu)\right],
\]

where \(\phi,\Phi\) are the standard normal density and CDF. Differentiating the bracket twice with respect to \(r\) gives \(\phi(r/\nu)/\nu\), so

\[
D^2\mathbb E[g(p+\varepsilon)]
=-\frac{w^{\otimes 3}}{s\nu}\phi(r/\nu).
\]

The output index and the two parameter indices form a symmetric third-order tensor. It is rank one in the single-switch model. Positive rescaling of the additional inequality by \(c>0\) changes \(w,s,r,\nu\) by factors \(c,c^2,c,c\), respectively, leaving the tensor unchanged. For isotropic noise \(\Sigma=\sigma^2I\), at the switching hyperplane \(r=0\),

\[
\sigma D^2\mathbb E[g(p+\sigma Z)]
=-\frac{w^{\otimes3}}{\sqrt{2\pi}\,s\|w\|}.
\]

This finite normalized limit explains why arbitrarily small noise can generate a large classical second derivative of the *smoothed* response even while the unsmoothed branches are affine. It does not imply small noise increases the information content of noisy data.

### Local-to-global error

Suppose \(x^\star=g\) on the ball \(B(p_0,\delta)\) with \(\delta>0\), and use isotropic noise. Let \(L_\star,L_g\) be global Euclidean Lipschitz constants. Both exist: the first follows from strong convexity, the second from its two affine pieces. With \(Z\sim N(0,I_n)\), differentiation of the Gaussian kernel yields

\[
D^2(m_{\sigma^2I}-\mathbb E[g(\cdot+\sigma Z)])(p_0)[v,h]
=\sigma^{-2}\mathbb E[(x^\star-g)(p_0+\sigma Z)
((Z^\top v)(Z^\top h)-v^\top h)].
\]

For unit \(v,h\), \(\|(x^\star-g)(p_0+\sigma Z)\|\le(L_\star+L_g)\sigma\|Z\|\), and the difference vanishes on the ball. Thus its bilinear operator norm is at most

\[
\frac{L_\star+L_g}{\sigma}\mathbb E\!\left[\|Z\|(\|Z\|^2+1)\mathbf 1_{\{\|Z\|\ge\delta/\sigma\}}\right].
\]

For fixed dimension and positive \(\delta\), this is exponentially small as \(\sigma\downarrow0\) up to polynomial factors. This estimate uses a global tail bound rather than extending a local Taylor formula over an unbounded Gaussian. It is **not** dimension-independent.

## 3. Multiple switches: an exact facet formula

There is a useful extension that does not assume a single uncertain multiplier. Choose a finite face-to-face polyhedral refinement of the critical-region subdivision. Such a refinement may introduce artificial internal faces, which have zero Jacobian jump. Let \(\mathcal F\) be its common codimension-one facets counted once, with relative interiors; intersections of lower dimension carry no facet measure. For each facet \(F\), let \(n_F\) be a Euclidean unit normal directed from its minus cell to its plus cell, and \(Q_F^-,Q_F^+\) their Jacobians.

Continuity implies \((Q_F^+-Q_F^-)t=0\) for all tangent directions \(t\perp n_F\): differentiate equality of the two affine maps along the facet. Both Jacobians are symmetric, so their difference is symmetric, has tangent space in its kernel, and must be of the form

\[
Q_F^+-Q_F^-=\alpha_F n_F n_F^\top,\qquad
\alpha_F=n_F^\top(Q_F^+-Q_F^-)n_F.
\]

Consequently the distributional second derivative of the vector-valued optimizer map is the tensor-valued measure

\[
D^2x^\star=\sum_{F\in\mathcal F}\alpha_F n_F^{\otimes3}\,
\mathcal H^{n-1}\!\restriction_F.
\]

**Proof.** The first distributional derivative is the piecewise-constant ordinary Jacobian because \(x^\star\) is continuous and locally Lipschitz. Integrating its derivative against any compactly supported smooth test function cell by cell, the divergence theorem produces the jump \( (Q_F^+-Q_F^-)\otimes n_F\) on each common facet. Boundary terms at infinity vanish for a compactly supported test function. Lower-codimension intersections carry zero surface measure. Substitute the symmetric rank-one jump identity. Reversing the orientation changes both \(n_F\) and \(\alpha_F\)'s signs and leaves the tensor unchanged.

Convolving the measure with the Gaussian density \(k_\Sigma\) therefore gives the exact identity

\[
\boxed{D^2m_\Sigma(p)=
\sum_{F\in\mathcal F}\alpha_F n_F^{\otimes3}
\int_F k_\Sigma(p-q)\,d\mathcal H^{n-1}(q).}
\]

All integrals are finite for positive definite \(\Sigma\) and a finite subdivision; differentiation under convolution is justified by the Lipschitz growth of \(x^\star\). This formula remains valid at intersections of several switching facets. It only uses the actual affine maps and their jumps, so redundant positive constraint rescalings or artificial subdivisions do not change the measure. It is not a theorem for the raw multiplier vector, which can be nonunique or coordinate-dependent.

For isotropic noise and a facet contained in \(n_F^\top q=c_F\), its weight is at most the integral over the full containing hyperplane,

\[
0\le \int_F k_{\sigma^2I}(p-q)dS(q)
\le \frac{1}{\sigma}\phi((n_F^\top p-c_F)/\sigma).
\]

In particular, omission of any known collection of facets bounds the tensor norm error by the sum of the corresponding \(|\alpha_F|\) times these weights. The exact integral is tighter than this hyperplane bound when a hyperplane passes near \(p\) but its actual facet is far away. This is a structural formula, not an efficient facet enumeration algorithm. The number of critical regions may be exponential, and the estimate need not be uniform in graph size.

If a single facet is associated with adding one constraint, \(\Delta Q=-ww^\top/s\) in the orientation \(n=w/\|w\|\); the hyperplane formula recovers Section 2. At a multiple-switch junction, the sum generally has rank larger than one. For instance, \(H=I_2,\ C=(-\infty,0]^2\) gives a sum of two independent axis tensors at the origin.

## 4. A caution about decision quality

For the fixed convex set \(C\), the mean optimizer \(m_\Sigma\) is feasible by convexity. But for the expected objective \(E[\frac12x^\top Hx-(p+\varepsilon)^\top x]\), with a zero-mean perturbation and a decision fixed before observing it, the optimal decision is \(x^\star(p)\), not \(m_\Sigma(p)\). In the scalar failure case at \(p=0\), the mean optimizer equals \(-\sigma/\sqrt{2\pi}\); its expected-cost excess over \(0\) is \(\sigma^2/(4\pi)\). A smoothing response or a small prediction error is therefore not a new optimum, a stability claim, or a safety certificate. This distinction matters for noisy robot measurements and partially observed control.

## 5. Reproducible numerical checks

Run from the repository root:

```sh
node experiments/gaussian_switching_curvature.js
```

The dependency-free script uses \(H=\begin{bmatrix}2&-1\\-1&2\end{bmatrix}\). It compares the analytic formula with direct deterministic midpoint quadrature of the Gaussian score identity using exact active-set solutions of the original QP (not the facet formula). The domain is \([-8,8]^2\) in standard-normal coordinates; steps 0.02 and 0.01 are used. These are numerical checks, not interval-certified integration bounds.

| QP / mean | Noise SD | Max abs tensor difference (step 0.02) | Max abs tensor difference (step 0.01) |
|---|---:|---:|---:|
| Single inequality \(x_2\le0\), \(p=0\) | .10 | 7.930e-6 | 1.982e-6 |
| Both \(x_1,x_2\le0\), \(p=(.10,-.03)\) | .12 | 4.038e-5 | 4.911e-6 |
| Both inequalities, \(p=0\) | .12 | 1.757e-5 | 4.392e-6 |

The single-switch entry \(\partial^2m_1/\partial p_1\partial p_2=-0.5947080387\). The two-switch formula includes four facet rays, with Gaussian ray integrals evaluated by one-dimensional normal CDFs. All assertions passed when the same JavaScript was evaluated in a V8 runtime; the node CLI itself was not invoked. No robot validation or computational advantage is claimed.

## 6. Prior art and open questions

The underlying pieces are established mathematics: multiparametric QP critical regions, weak derivatives of piecewise-affine maps, Gaussian convolution, and Gaussian positive-part moments. This contribution is an explicit synthesis and check for the repository, **not an assertion of novelty**.

- P. Tøndel, T. A. Johansen and A. Bemporad, *An Algorithm for Multi-Parametric Quadratic Programming and Explicit MPC Solutions*, CDC 2001: [original paper](https://cse.lab.imtlucca.it/~bemporad/publications/papers/cdc01-mpqp-petter.pdf).
- Teichrib, König and Schulze Darup, *Towards learning-enhanced solvers for multi-parametric optimization*, 2026, [arXiv:2610.16520](https://arxiv.org/abs/2610.16520). Fixed-region dual projected-gradient step-size structure motivates separating the geometry of the solution map from solver iteration.
- Hadou and Ribeiro, *Unrolled Neural Networks for Constrained Optimization*, 2026, [arXiv:2601.17274](https://arxiv.org/abs/2601.17274). Nested primal/dual learning is a different target from exact local structural response.
- Kuang and Lin, *Exact Gaussian Moment Matching for Residual Networks: a Second-Order Method*, 2026, [arXiv:2601.22307](https://arxiv.org/abs/2601.22307). Exact one-layer Gaussian-input moments do not make repeated Gaussian reclosure exact. The facet representation here instead refers directly to the whole QP solution.
- For standard probabilistic smoothing, see [Smoothing approximations for piecewise smooth functions: A probabilistic approach](https://doi.org/10.3934/naco.2021033). Search for sharper existing results on distributional derivatives of polyhedral projections and stochastic parametric QPs before making research novelty claims.

Potential next steps: (i) derive a useful local facet truncation certificate without enumerating the entire active-set atlas; (ii) investigate spatial locality of the facet normal and jump coefficients under uniform conditioning, rather than assuming it from branchwise EDS alone; (iii) handle singular/degenerate or nonpolyhedral interfaces and separate model uncertainty from measurement noise. The present fixed-polyhedral QP result does not solve those problems.
