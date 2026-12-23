# Research agent instructions

Read [RESEARCH_GOAL.md](RESEARCH_GOAL.md) first. It defines the long-term objective and mandatory benchmarks.

The objective is a more general, simpler and more useful KKT theory, not more named concepts or publications. Start with a concrete failure case. Check existing literature and methods. Prove a result or provide a counterexample. Verify code and report actual numerical outcomes. Record assumptions, limitations, and unresolved questions. Preserve the existing sensitivity manuscript as preliminary work. Do not silently weaken theorem statements or confuse stationarity with optimality.

First task: create a reproducible failure-case suite with exact reference answers, then implement finite-scale optimality certificates and compare them against classical KKT and appropriate established baselines. Work in small verifiable commits. Continue from the latest research log, and record negative results as well as positive ones. Ask for human review when a mathematical claim remains uncertain. Do not claim independent verification, practical improvement or novelty without evidence.
