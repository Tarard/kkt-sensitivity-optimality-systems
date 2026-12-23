# Beyond KKT: A Multiscale Geometry of Optimality, Sensitivity, and Information

An open research draft on **KKT systems, higher-order sensitivity analysis, Steiner-tree locality, nonsmooth optimality maps, and optimal control**.

[Read the mathematical manuscript](MANUSCRIPT.md) | [Numerical results and separating example](RESULTS.md) | [Reproduce the experiments](experiments/README.md)

## Central questions

Can the KKT optimality map reveal not only stationary solutions, but also the geometry of information propagation and changes across active-set branches?

The project develops six complementary perspectives: tree-structured sensitivity, recursive elimination, spectral compression, stochastic response, dual quotients, and information requirements.

### Main mathematical results

1. **Uniform multipoint Steiner decay.** Under finite-range coupling and uniform Euclidean conditioning, every fixed-order derivative has a bound proportional to exp(-b τ), where τ is the minimum connecting tree of its terminals. The same sufficient exponent b works at all orders.
2. **Interbranch locality.** At a common nonsmooth interface with uniformly regular residual branches, changes in derivative jets obey a marked Steiner bound through at least one switched residual row.
3. **Weighted tensor bounds.** Under the stronger weighted inverse row-summability condition, the full derivative tensor has a uniform weighted row norm. Analytic majorants yield local Taylor truncation bounds.

These results are conditional mathematical arguments. The manuscript also identifies established mathematical tools, counterexamples, and open conjectures. It does not claim a universal replacement for KKT, a general solution of contact nonsmoothness, a peer-reviewed result, or a certified robot controller.

## Status

Unreviewed open research draft, December 2026. AI-assisted derivation and numerical experiments. Independent proof checking and prior-art review are welcome. Attribution remains open; no institutional endorsement or publication claim is implied.

## Reproduction

The experiments use deterministic synthetic models, not traffic or robot data. Python 3, NumPy and SciPy suffice for the core checks. Matplotlib generates figures in the extended scripts.

## Search keywords

KKT, Karush–Kuhn–Tucker, exponential decay of sensitivity (EDS), graph-structured nonlinear optimization, implicit function theorem, rooted trees, Steiner tree, high-order derivatives, nonsmooth optimization, active-set methods, robotics, optimal control, MPC, tensor geometry, site.

## Feedback

Please use GitHub Issues to report a proof gap, missing citation, counterexample, or reproduction problem. Distinguish a mathematical counterexample from a numerical failure.
