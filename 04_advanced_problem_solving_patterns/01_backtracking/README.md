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

## 2. Practice questions

[Open the complete question index](questions/README.md) for problem links, approach cues and related concepts.

| Practice group | Questions |
|---|---:|
| Must-do | 7 |
| Strengthening | 4 |
| Advanced / prerequisites | 2 |

## 3. Key concepts

Use start index for unordered choices, used indices for permutations, sorted same-depth skipping for duplicates. For positive candidates, remaining target decreases on reuse; zero or negative candidates invalidate that termination argument. For grids, mark and restore cells, and check bounds before indexing. Pruning removes only branches proved impossible; memoization is valid only when the key captures all relevant state. Enumeration is output-sensitive: subsets require Θ(n·2^n) total element copies in worst case, permutations Θ(n·n!).

[Revision](concepts/07_detailed_revision_cheatsheet.ipynb) · [Phase 04](../README.md) · [Study format](../../00_guide/dsa_study_format.md)
