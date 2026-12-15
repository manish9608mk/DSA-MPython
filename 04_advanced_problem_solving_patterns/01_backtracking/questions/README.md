# Backtracking — practice

[Concept roadmap](../README.md) · [Revision](../concepts/07_detailed_revision_cheatsheet.ipynb)

## Stage A — 7 must-do questions

- [Q01 — Subsets (LC 78)](01_subsets_and_combinations.ipynb) — **Medium**. At each depth append a snapshot, then choose indices at or after start. Each subset corresponds to its unique increasing index sequence. [Concept](../concepts/02_subsets_and_combinations.ipynb).
- [Q02 — Subsets II (LC 90)](01_subsets_and_combinations.ipynb) — **Medium**. Skip equal choices only at the same recursion depth; deeper equal values remain selectable. [Concept](../concepts/02_subsets_and_combinations.ipynb).
- [Q03 — Combinations (LC 77)](01_subsets_and_combinations.ipynb) — **Medium**. At path length d, still need k-d values; restrict next choice to n-(k-d)+1 so enough remain. [Concept](../concepts/02_subsets_and_combinations.ipynb).
- [Q04 — Combination Sum (LC 39)](01_subsets_and_combinations.ipynb) — **Medium**. Recurse with same index on reuse and increasing indices across choices; remaining decreases strictly. [Concept](../concepts/02_subsets_and_combinations.ipynb).
- [Q05 — Permutations II (LC 47)](02_permutations_and_balanced_choices.ipynb) — **Medium**. Choose a value with positive remaining frequency, decrement, explore, restore; each value sequence is generated once. [Concept](../concepts/03_permutations.ipynb).
- [Q06 — Generate Parentheses (LC 22)](02_permutations_and_balanced_choices.ipynb) — **Medium**. Add open if opens<n; add close if closes<opens. All completed paths valid. [Concept](../concepts/03_permutations.ipynb).

### Additional practice

- [Q11 — Letter Combinations of a Phone Number (LC 17)](04_duplicate_choices_and_constraint_search.ipynb) — **Medium**. Backtracking fixes one character at each depth, appends a copy at depth n, then restores. [Concept](../concepts/04_constraint_problems.ipynb).

## Stage B — 4 strengthening questions

- [Q07 — Word Search (LC 79)](03_grid_and_partition_constraints.ipynb) — **Medium**. DFS state includes position, matched prefix and visited path. Mark before recursion, restore even on success. [Concept](../concepts/04_constraint_problems.ipynb).
- [Q08 — Palindrome Partitioning (LC 131)](03_grid_and_partition_constraints.ipynb) — **Medium**. At each index try only palindromic endings, record complete path. [Concept](../concepts/04_constraint_problems.ipynb).

### Additional practice

- [Q10 — Combination Sum II (LC 40)](04_duplicate_choices_and_constraint_search.ipynb) — **Medium**. Sort; DFS chooses indices in increasing order. [Concept](../concepts/04_constraint_problems.ipynb).
- [Q13 — Restore IP Addresses (LC 93)](04_duplicate_choices_and_constraint_search.ipynb) — **Medium**. DFS chooses 1–3 digit segments, rejects leading zeros and values>255. [Concept](../concepts/04_constraint_problems.ipynb).

## Stage C — 2 prerequisite-based applications

- [Q09 — N-Queens (LC 51)](03_grid_and_partition_constraints.ipynb) — **Hard**. Maintain sets of columns, r-c and r+c, restore after each branch. [Concept](../concepts/04_constraint_problems.ipynb).

### Additional practice

- [Q12 — Sudoku Solver (LC 37)](04_duplicate_choices_and_constraint_search.ipynb) — **Hard**. Maintain row/column/box sets (or masks); choose blank with fewest legal digits (MRV) to fail early. [Concept](../concepts/04_constraint_problems.ipynb).

[Study format](../../../00_guide/dsa_study_format.md) · [Back to chapter](../README.md)
