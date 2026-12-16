# Sliding Window in Python — DSA learning roadmap

**7 concept/revision notebooks · 8 practice notebooks · 19 question entries.**

Learn how contiguous windows avoid repeated work, starting with rolling totals and progressing to frequency maps, exact-count transformations and monotonic deques. Prerequisites: Arrays, Strings, Hashing and Two Pointers.

## 1. Concept study order

| Order | Notebook | Skill |
|---|---|---|
| 00 | [Sliding Window — from zero to a first working solution](concepts/00_sliding_window_and_python_basics.ipynb) | Index conventions, rolling state |
| 01 | [Fixed-size windows — sums, counts and frequency state](concepts/01_fixed_size_windows.ipynb) | Fixed size updates |
| 02 | [Variable windows — expand, shrink and prove safety](concepts/02_variable_windows_and_monotonicity.ipynb) | Monotone shrink and expand |
| 03 | [Frequency windows — duplicates, distinct counts and last positions](concepts/03_frequency_and_distinct_windows.ipynb) | Counts and deficits |
| 04 | [Counting windows — at most K, exactly K and products](concepts/04_counting_windows_and_exactly_k.ipynb) | Count suffixes and exact-K |
| 05 | [Advanced windows — monotonic deque and signed sums](concepts/05_monotonic_deque_and_advanced_windows.ipynb) | Deque and signed sums |
| 06 | [Sliding Window — detailed revision cheatsheet](concepts/06_detailed_revision_cheatsheet.ipynb) | Templates and revision |

## 2. Practice questions

[Open the complete question index](questions/README.md) for problem links, approach cues and related concepts.

| Practice group | Questions |
|---|---:|
| Must-do | 11 |
| Strengthening | 3 |
| Advanced / prerequisites | 5 |

## 3. Connect to previous chapters

- [Arrays](../../01_foundations/02_arrays/README.md) — contiguous subarrays and running sums.
- [Strings](../../01_foundations/03_strings/README.md) — character counts and substring contracts.
- [Hashing](../../01_foundations/04_hashing/README.md) — frequency state and exact-count transformations.
- [Two Pointers](../02_two_pointers/README.md) — aggregate pointer movement and invariants.

## 4. Key concepts

Explain when a condition is monotone, derive longest versus shortest update timing, count suffixes without enumeration, handle duplicate requirements, and justify deque dominance. Test empty inputs, strict inequalities and signed counterexamples. Use the [agreed five-section study format](../../00_guide/dsa_study_format.md). Each code cell contains its own assertions; run all cells in order with Python 3.10+.

[Revision](concepts/06_detailed_revision_cheatsheet.ipynb) · [Phase 02](../README.md) · Next: [Prefix Sum & Difference Array](../04_prefix_sum_difference_array/README.md)
