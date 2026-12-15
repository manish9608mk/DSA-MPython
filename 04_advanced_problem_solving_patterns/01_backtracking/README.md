# Backtracking in Python — DSA learning roadmap

**8 concept/revision notebooks · 4 practice notebooks · 13 question entries.**

A route planner tries a branch, explores it, then returns to the junction before trying another. Backtracking enumerates decisions while maintaining a valid partial answer. The state includes the current path, next candidates and constraints; undo any mutation before the sibling branch. Python list append/pop at the end is amortized constant time. Copy a path when saving it; storing the same mutable list aliases every answer. Recursion stack uses O(depth), output size is separate.

## 1. Concept study order

- [00 beginner foundations](concepts/00_beginner_foundations.ipynb)
- [01 backtracking fundamentals](concepts/01_backtracking_fundamentals.ipynb)
- [02 subsets and combinations](concepts/02_subsets_and_combinations.ipynb)
- [03 permutations](concepts/03_permutations.ipynb)
- [04 constraint problems](concepts/04_constraint_problems.ipynb)
- [05 pruning and memoization](concepts/05_pruning_and_memoization.ipynb)
- [06 backtracking patterns](concepts/06_backtracking_patterns.ipynb)
- [99 detailed revision cheatsheet](concepts/07_detailed_revision_cheatsheet.ipynb)

## 2. Must-do — 7 questions

- [Q01 — Subsets (LC 78)](questions/01_subsets_and_combinations.ipynb) — **Medium**. At each depth append a snapshot, then choose indices at or after start. Each subset corresponds to its unique increasing index sequence.
- [Q02 — Subsets II (LC 90)](questions/01_subsets_and_combinations.ipynb) — **Medium**. Skip equal choices only at the same recursion depth; deeper equal values remain selectable.
- [Q03 — Combinations (LC 77)](questions/01_subsets_and_combinations.ipynb) — **Medium**. At path length d, still need k-d values; restrict next choice to n-(k-d)+1 so enough remain.
- [Q04 — Combination Sum (LC 39)](questions/01_subsets_and_combinations.ipynb) — **Medium**. Recurse with same index on reuse and increasing indices across choices; remaining decreases strictly.
- [Q05 — Permutations II (LC 47)](questions/02_permutations_and_balanced_choices.ipynb) — **Medium**. Choose a value with positive remaining frequency, decrement, explore, restore; each value sequence is generated once.
- [Q06 — Generate Parentheses (LC 22)](questions/02_permutations_and_balanced_choices.ipynb) — **Medium**. Add open if opens<n; add close if closes<opens. All completed paths valid.

- [Q11 — Letter Combinations of a Phone Number (LC 17)](questions/04_duplicate_choices_and_constraint_search.ipynb) — **Medium**. Backtracking fixes one character at each depth, appends a copy at depth n, then restores.

## 3. Strengthening — 4 questions

- [Q07 — Word Search (LC 79)](questions/03_grid_and_partition_constraints.ipynb) — **Medium**. DFS state includes position, matched prefix and visited path. Mark before recursion, restore even on success.
- [Q08 — Palindrome Partitioning (LC 131)](questions/03_grid_and_partition_constraints.ipynb) — **Medium**. At each index try only palindromic endings, record complete path.

- [Q10 — Combination Sum II (LC 40)](questions/04_duplicate_choices_and_constraint_search.ipynb) — **Medium**. Sort; DFS chooses indices in increasing order.
- [Q13 — Restore IP Addresses (LC 93)](questions/04_duplicate_choices_and_constraint_search.ipynb) — **Medium**. DFS chooses 1–3 digit segments, rejects leading zeros and values>255.

## 4. Advanced / prerequisites — 2 questions

- [Q09 — N-Queens (LC 51)](questions/03_grid_and_partition_constraints.ipynb) — **Hard**. Maintain sets of columns, r-c and r+c, restore after each branch.

- [Q12 — Sudoku Solver (LC 37)](questions/04_duplicate_choices_and_constraint_search.ipynb) — **Hard**. Maintain row/column/box sets (or masks); choose blank with fewest legal digits (MRV) to fail early.

## 5. Mastery checklist

Use start index for unordered choices, used indices for permutations, sorted same-depth skipping for duplicates. For positive candidates, remaining target decreases on reuse; zero or negative candidates invalidate that termination argument. For grids, mark and restore cells, and check bounds before indexing. Pruning removes only branches proved impossible; memoization is valid only when the key captures all relevant state. Enumeration is output-sensitive: subsets require Θ(n·2^n) total element copies in worst case, permutations Θ(n·n!).

[Practice roadmap](questions/README.md) · [Revision](concepts/07_detailed_revision_cheatsheet.ipynb) · [Phase 04](../README.md) · [Study format](../../00_guide/dsa_study_format.md)
