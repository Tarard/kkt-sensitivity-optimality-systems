# Long-term research goal: a better KKT

**One goal: a better KKT.** Develop a compact, representation-independent, computationally useful framework for optimality that covers more problems than classical smooth KKT. The inspiration is the unification of electromagnetism by Maxwell, not the invention of more terminology. This is a research goal, not a claim that arbitrary nonconvex problems can be solved efficiently.

## Research contract

Start from an explicit failure of classical KKT. Compare against the strongest relevant established methods before proposing an extension. Prove what the proposed object guarantees and what it cannot guarantee. Prefer a simple common principle over separate patches. Distinguish assumptions, theorem, proof, conjecture, counterexample and empirical observation. Never claim novelty solely because a literature search found no match.

## Phase 1 — Foundations and prior art

Use the following as a starting reading list, not an exhaustive review.

| Topic | Source | Relevance |
|---|---|---|
| Intrinsic geometry and generalized derivatives | Rockafellar and Wets, *Variational Analysis*, 1998. https://doi.org/10.1007/978-3-642-02431-3 | Extended-real objectives, normal cones, subdifferentials, set convergence |
| Degeneracy | Andreani, Haeser and Martínez, *A New Sequential Optimality Condition for Constrained Optimization and Algorithmic Consequences*, 2011. https://doi.org/10.1137/090777189 | Sequential conditions independent of classical constraint qualifications |
| Degeneracy and complementarity | *A Sequential Optimality Condition Related to the Quasi-normality Constraint Qualification and Its Algorithmic Consequences*. https://doi.org/10.1137/17M1147330 | PAKKT; limits of ordinary AKKT |
| Solution mappings | Dontchev and Rockafellar, *Implicit Functions and Solution Mappings*, 2nd ed., 2014. https://doi.org/10.1007/978-1-4939-1037-3 | Generalized equations, metric regularity, set-valued sensitivity |
| Nonsmooth numerical methods | Qi and Sun, *A Nonsmooth Version of Newton's Method*, 1993. https://doi.org/10.1007/BF01581275 | Generalized Jacobians and semismooth Newton |
| Higher-order criticality | Cartis, Gould and Toint, *Second-Order Optimality and Beyond*, 2018. https://doi.org/10.1007/s10208-017-9363-y | Taylor-based optimality measures and evaluation complexity |
| Nonconvex constraints | Cartis, Gould and Toint, *Optimality of Orders One to Three and Beyond*. https://arxiv.org/abs/1705.07285 | High-order necessary conditions and evaluation complexity |
| Quantitative error bounds | Drusvyatskiy and Lewis, *Error Bounds, Quadratic Growth, and Linear Convergence of Proximal Methods*. https://arxiv.org/abs/1602.06661 | Conditions connecting residuals to distance to solution sets |
| Weak convexity | Davis and Drusvyatskiy, *Stochastic Model-Based Minimization of Weakly Convex Functions*. https://doi.org/10.1137/18M1178244 | Moreau envelope as a computable stationarity measure |
| Contact and complementarity | Scholtes, *Convergence Properties of a Regularization Scheme for Mathematical Programs with Complementarity Constraints*. https://doi.org/10.1137/S1052623499361233 | Specialized stationarity and regularization for MPCCs |

Read the relevant full texts before using their theorems. Track exact theorem numbers, assumptions, and overlaps with proposed contributions.

## Phase 2 — A shared mathematical object

For a nonempty closed feasible set C(p), define F_p(x)=f(x,p)+δ_C(p)(x). The indicator is zero on C(p) and +∞ elsewhere. At a finite feasible point define

$$
\Phi_r(x;p)=F_p(x)-\inf_{\|y-x\|\le r}F_p(y).
$$

This finite-scale improvement gap is intrinsic to the constrained objective, not to its constraint representation. It is not proposed as a novel definition: localized value functions, gap functions, trust-region criticality and related constructions must be compared first.

Basic facts: Φ_r≥0, it is nondecreasing in r, and Φ_r=0 for some positive r is equivalent to local minimality. Φ_r=0 for all positive r is equivalent to global minimality. These statements use the extended-real objective and do not require differentiability or a constraint qualification. The gap may be infinite. Exact evaluation can be as hard as the original optimization problem.

### First technical target: certificates, not another residual

Construct a pair of finite-scale bounds

$$
0\le L_r(x;p)\le\Phi_r(x;p)\le U_r(x;p).
$$

For a feasible trial y in the ball, L=max(0,F_p(x)-F_p(y)) is valid. For a certified lower bound ell on the localized minimum, U=F_p(x)-ell is valid. These are elementary starting points, not new results. Seek cheap, tightening lower models, relaxations and feasible descent witnesses. For a smooth objective with known Lipschitz gradient constant M on the ball, the bound f(y)≥f(x)+∇f(x)·(y-x)−M||y-x||²/2 gives an initial lower model. Use appropriate nonsmooth or interval models where derivatives are not available.

Deliver an algorithm that can return one of three honest outcomes: certified ε-optimality at radius r; a feasible improving witness; or inconclusive with explicit bounds. Never equate a small stationarity residual with a small objective gap without a valid error bound. Treat infeasible starts separately.

### Candidate unification questions

- Can one intrinsic object recover classical KKT stationarity under a suitable constraint qualification, generalized stationarity without it, and finite-radius optimality as distinct consequences?
- Can the gap bounds be built from local data with a cost lower than solving the original problem, for useful problem classes?
- Can parameter changes update those bounds across active-set switches without assuming a differentiable solution?
- Can the existing Tree-EDS locality theory reduce certificate computation under its stated regularity assumptions?
- Can the algorithm identify lack of regularity rather than silently return an unreliable answer?

Do not force all questions into one theorem. Negative results and precise impossibility bounds count as progress.

## Phase 3 — Mandatory failure cases

Implement exact or independently checkable reference answers first.

| Case | Example | What must be tested |
|---|---|---|
| Degenerate constraints | min x, subject to x²≤0 | Unique optimum; no classical KKT multiplier |
| Equivalent constraint representations | x=0, x²=0, x⁴=0 | Same feasible set and gap, distinct multiplier behavior |
| Nonsmooth objective | min abs(x) | Valid optimality without a classical derivative |
| First-order ambiguity | x⁴ versus −x⁴ at zero | Same first- and second-order jets, different local optimality |
| Active-set switch | min (x−p)²/2, x≥0 | Continuous but nondifferentiable solution max(0,p) |
| Singular solution map | min x⁴/4−px | Solution cube_root(p); no local Lipschitz sensitivity at zero |
| Discontinuous global minimizer | min (x²−1)²−px on [−2,2] | Global optimal branch changes at p=0; distinguish local minima from global selection |
| Complementarity | min (x−1)²+(y−1)², x,y≥0, xy=0 | Multiple optimal modes; standard constraint qualifications can fail |
| Large graph | Coupled convex or nonconvex chains and binary trees | Accuracy, certificate cost and graph-size dependence |

For each case report feasibility, stationarity type, exact or certified reference gap, certificate interval, elapsed time and failure status. Do not treat empirical success as proof.

## Phase 4 — Practical problems and comparisons

Progress from one-dimensional exact examples to small polynomial and piecewise-smooth problems. Use verified interval or convex relaxation bounds where appropriate. Then test larger constrained optimization, contact complementarity, actuator limits and uncertainty. Compare against established methods, including SQP, semismooth Newton, augmented Lagrangian methods, and relevant global or certified optimization methods when the target is global.

Separate a mathematical optimizer from a physical safety guarantee. Robot experiments need an independently established feasibility and safety mechanism. Do not claim real-time suitability without measurements.

## Success criteria

1. Recover classical KKT in its applicable regime, without confusing necessity and sufficiency.
2. Handle concrete cases where classical KKT is absent, insufficient or numerically unreliable.
3. Produce a certified answer or explicitly report uncertainty.
4. Demonstrate a measurable practical advantage on at least one well-defined problem class against appropriate baselines.
5. Explain the scope and limitations using as few independent mathematical principles as possible.

## Current status and next action

Existing MANUSCRIPT.md and RESULTS.md document earlier sensitivity investigations. They are candidate tools, not the final theory. They are unreviewed and need independent proof and prior-art checks.

Start by building a reproducible failure-case suite and a literature matrix. Next derive and verify finite-scale certificates for low-dimensional problems using exact reference gaps. Only then seek a general theorem or extend to robotics. Keep a chronological research log and record failed approaches. Do not fabricate experiments or citations. Commit each independently verified increment.
