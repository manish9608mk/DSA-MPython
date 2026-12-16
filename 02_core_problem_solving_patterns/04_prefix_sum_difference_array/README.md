# Prefix Sum & Difference Array in Python — DSA learning roadmap

**7 concept/revision notebooks · 7 practice notebooks · 18 question entries.**

Learn cumulative states from daily ledgers, then derive exact subarray counting, remainder states, offline updates and rectangles. Prerequisites: Arrays, Hashing and Sliding Window.

## 1. Concept study order

| Order | Notebook |
|---|---|
| 00 | [Prefix sums — running totals and Python basics](concepts/00_prefix_sum_and_python_basics.ipynb) |
| 01 | [Static range queries and prefix/suffix summaries](concepts/01_range_queries_and_prefix_suffix.ipynb) |
| 02 | [Prefix sums + hashing — exact subarray conditions](concepts/02_prefix_hashing_exact_subarrays.ipynb) |
| 03 | [Modulo, XOR and transformed prefix states](concepts/03_modulo_xor_and_state_transforms.ipynb) |
| 04 | [Difference arrays — range updates as boundary events](concepts/04_difference_array_and_range_updates.ipynb) |
| 05 | [2D prefix and difference arrays — rectangles](concepts/05_two_dimensional_prefix_and_difference.ipynb) |
| 06 | [Prefix sums and difference arrays — detailed revision](concepts/06_detailed_revision_cheatsheet.ipynb) |

## 2. Practice questions

[Open the complete question index](questions/README.md) for problem links, approach cues and related concepts.

| Practice group | Questions |
|---|---:|
| Must-do | 10 |
| Strengthening | 5 |
| Advanced / prerequisites | 3 |

## 3. Connect to Foundations and other patterns

[Arrays](../../01_foundations/02_arrays/README.md) — range conventions and matrix traversal. [Hashing](../../01_foundations/04_hashing/README.md) — frequency maps. [Sliding Window](../03_sliding_window/README.md) — contrast monotone windows with signed exact sums. [Sorting](../01_sorting/README.md) — event sweep and merge-based counting.

## 4. Key concepts

Derive half-open and inclusive formulas, explain query-before-insert and earliest/latest positions, prove remainder and XOR cancellation, apply difference events including sentinel boundaries, and trace 2D inclusion-exclusion. Explain why immutable prefix arrays do not support cheap online updates. The [five-section study standard](../../00_guide/dsa_study_format.md) applies throughout.

[Revision](concepts/06_detailed_revision_cheatsheet.ipynb) · [Phase 02](../README.md) · Next: [Binary Search](../05_binary_search/README.md)
