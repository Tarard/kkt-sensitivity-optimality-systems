# Reproduction

Run from this directory with Python 3 and the packages in requirements.txt.

```bash
python -m pip install -r requirements.txt
python chain_experiment.py
python tree_jets.py
python branch_experiment.py
python binary_tree_experiment.py
python extended_experiments.py
```

The chain script compares multipoint decay through order three. The tree-jets script evaluates derivatives through order six using the set-partition recursion and checks a truncated inverse. The branch script compares free and binding constraint branches, with independent finite-difference checks. The binary-tree script uses a sparse binary tree with up to 16,383 nodes. The extended script checks the recursive, spectral, stochastic, quotient, information, and branch-atlas perspectives.

Scripts write numerical data to JSON. These are synthetic illustrations, not independent proof verification, robot experiments or performance guarantees.
