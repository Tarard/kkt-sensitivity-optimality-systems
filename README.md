# Beyond KKT — Toward a More General and Useful KKT Theory

**One goal: a better KKT.**

[Long-term research goal and roadmap](RESEARCH_GOAL.md) · [Research agent instructions](AGENTS.md)

Karush–Kuhn–Tucker (KKT) conditions are central to constrained optimization. Yet they can be difficult to apply when regularity fails, the solution is nonsmooth, constraints change, or a large system exceeds available computational resources.

This project asks a fundamental question: **Can we develop a more general, simpler, and more useful formulation of optimality?**

## The vision

The inspiration is Maxwell's synthesis of electromagnetism. Rather than accumulating separate formulas for individual phenomena, Maxwell brought them together within a unified mathematical framework.

We want to pursue a similar idea for KKT. We want to understand which parts of classical KKT are fundamental, which depend on restrictive assumptions, and which prevent its practical use. The aim is to find a small set of mathematical principles that describe optimality across a wider class of problems.

A better KKT should recover the classical conditions when their assumptions hold. It should also explain what replaces them when those assumptions fail, what guarantees remain available, and how to compute useful solutions.

The goal is not to add mathematical complexity for its own sake. A new concept earns its place only if it resolves a concrete limitation, unifies existing results, weakens necessary assumptions, or makes optimization easier to use.

## What should a better KKT accomplish?

- **Generality:** handle a wider class of constrained problems, including nonsmooth and degenerate cases.
- **Unification:** explain the relationship between classical KKT, normal cones, generalized equations, and other existing optimality conditions.
- **Practicality:** support computation when constraints switch, models are uncertain, or the optimization problem is large.
- **Clarity:** distinguish stationarity, feasibility, local optimality, and global optimality. State exactly when each guarantee holds.
- **Simplicity:** derive the widest useful consequences from the fewest necessary principles.

These are research objectives, not claims that one universal optimality condition can solve every optimization problem. General nonconvex optimization and discontinuous solution maps impose fundamental limits.

## Start from real problems

We will judge each proposed extension against a problem that classical KKT cannot adequately describe or that existing methods struggle to solve. Examples include robotic contact, degenerate constraints, changes in active sets, noisy measurements, and large coupled optimal control systems.

For each problem, establish the limitation, identify the strongest existing theory, derive a mathematical result, and test whether it offers an actual improvement. If an established method already solves the problem, use it rather than rename it.

## Current research

[Read the mathematical manuscript](MANUSCRIPT.md) | [Numerical results and separating example](RESULTS.md) | [Reproduce the experiments](experiments/README.md)

*Beyond KKT: A Multiscale Geometry of Optimality, Sensitivity, and Information* is an initial exploration, not the final unified theory.

The current directions are tree-structured sensitivity, recursive elimination, spectral compression, stochastic response, dual quotients, information requirements, and nonsmooth branch locality. They are candidate tools, not seven independent goals. We may combine or discard them as the research progresses.

### Preliminary mathematical results

1. **Uniform multipoint Steiner decay.** Under finite-range coupling and uniform Euclidean conditioning, every fixed-order derivative has a bound proportional to exp(-b τ), where τ is the minimum connecting tree of its terminals. The same sufficient exponent b works at all orders.
2. **Interbranch locality.** At a common nonsmooth interface with uniformly regular residual branches, changes in derivative jets obey a marked Steiner bound through at least one switched residual row.
3. **Weighted tensor bounds.** Under the stronger weighted inverse row-summability condition, the full derivative tensor has a uniform weighted row norm. Analytic majorants yield local Taylor truncation bounds.

These results describe locality in regular optimality systems. They do not yet resolve singular branches, discontinuous solutions, or general robotic contact. The manuscript also identifies established mathematical tools, counterexamples, and open conjectures.

## Status and open collaboration

This is an open, AI-assisted research project, not a journal submission. The December 2026 manuscript is an unreviewed research draft. Independent proof checking, prior-art review, counterexamples, and practical test problems are welcome.

The value of this project will depend on whether it produces a better KKT, not on how many new mathematical terms, theorems, or papers it generates.

Please use GitHub Issues to report a concrete limitation of existing optimality conditions, a proof gap, a missing citation, or a reproduction problem. No institutional endorsement, peer review, or certified controller is implied.

## Reproduction

The experiments use deterministic synthetic models, not traffic or robot data. Python 3, NumPy and SciPy suffice for the core checks. Matplotlib generates figures in the extended scripts.

## Search keywords

KKT, Karush–Kuhn–Tucker, generalized optimality conditions, constrained optimization, nonlinear programming, nonsmooth optimization, variational analysis, generalized equations, constraint degeneracy, active-set methods, exponential decay of sensitivity (EDS), graph-structured nonlinear optimization, implicit function theorem, rooted trees, Steiner tree, high-order derivatives, robotics, optimal control, MPC, tensor geometry, site.
