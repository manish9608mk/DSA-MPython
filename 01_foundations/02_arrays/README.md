# Arrays — learn, derive, practice

This chapter uses Python lists as the primary interview data structure. It assumes you have studied [Time & Space Complexity](../01_time_and_space_complexity/). All required examples use the standard library. NumPy is optional context only.

## Why study arrays?

Arrays represent ordered records, time-series measurements, buffers, grids, and indexed data. They are the foundation of hashing, two pointers, sliding window, prefix sums, binary search, and many DP problems. The goal is to recognize a problem's structure, not memorize a solution.

## Study order

| Order | Notebook | Learn |
|---:|---|---|
| 1 | [Array foundations and Python lists](concepts/01_array_foundations_and_python_lists.ipynb) | Indexing, memory, CRUD, traversal, copy/slice, typed arrays, optional NumPy |
| 2 | [Scanning, two pointers and in-place](concepts/02_scanning_two_pointers_and_in_place.ipynb) | Running state, compaction, merge, rotate, majority, partition |
| 3 | [Subarrays, prefix/suffix and Kadane](concepts/03_subarrays_prefix_suffix_and_kadane.ipynb) | Contiguity, baseline derivation, variants, prefix/product |
| 4 | [Index as hash and cyclic placement](concepts/04_index_as_hash_and_cyclic_placement.ipynb) | Missing/duplicate IDs, sign marking, XOR |
| 5 | [Matrices and 2D arrays](concepts/05_matrices_and_2d_arrays.ipynb) | Coordinates, rotation, spiral, diagonal, zeroes, sorted search |
| 6 | [Core practice 01 (Q01–12)](questions/01_fundamentals_and_in_place.ipynb) | Scanning and in-place |
| 7 | [Core practice 02 (Q13–27)](questions/02_subarrays_index_tricks_and_matrices.ipynb) | Subarrays, range, missing IDs and matrices |
| 8 | [Mixed interview applications (Q28–46)](questions/03_mixed_interview_applications.ipynb) | Cross-topic problems; revisit after prerequisites |
| 9 | [Detailed revision cheat sheet](06_detailed_revision_cheatsheet.ipynb) | Rules, formulas, invariants, complexity and common mistakes |

Start with concepts 01–02, then Q01–12. Study concepts 03–05 before Q13–27. The mixed set is optional for this first pass; it retains problems from the original collection and adds useful variants. Each practice question has a baseline, improvement, correctness reasoning, complexity, executable implementation and example assertions.

## Study method

1. Read the real-world motivation and invariant.
2. Trace the example manually before running the code.
3. Attempt the practice problem without looking at its solution.
4. Explain time, auxiliary space, output and assumptions.
5. Try edge cases and reimplement the solution without notes.

The previous collection had duplicate copies of some questions, a misnamed Search Insert Position file and two different inversion problems under the same name. The new notebooks separate these tasks and consolidate overlapping notes. The original versions remain available through Git history. No need to use NumPy in coding interviews.

[Return to Foundations](../README.md)
