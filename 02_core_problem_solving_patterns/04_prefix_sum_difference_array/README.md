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

## 2. Must-do — 10 questions

- [Q01 — Running Sum of 1d Array (LC 1480)](questions/01_running_totals_and_static_queries.ipynb) — **Easy**. Maintain total of processed elements; append it after adding each value.
- [Q02 — Range Sum Query — Immutable (LC 303)](questions/01_running_totals_and_static_queries.ipynb) — **Easy**. Store P[0]=0 and P[i+1]=P[i]+a[i]. Subtract P[l] from P[r+1].
- [Q03 — Find Pivot Index (LC 724)](questions/01_running_totals_and_static_queries.ipynb) — **Easy**. Grand total minus left total minus current gives right sum. Update left after testing.

- [Q04 — Product of Array Except Self (LC 238)](questions/02_prefix_suffix_summaries.ipynb) — **Medium**. Store prefix products directly in output, multiply by rolling suffix in reverse.

- [Q06 — Subarray Sum Equals K (LC 560)](questions/03_exact_sum_and_prefix_maps.ipynb) — **Medium**. For current prefix p, count earlier p-k values. Seed empty prefix; query before insert.
- [Q07 — Contiguous Array (LC 525)](questions/03_exact_sum_and_prefix_maps.ipynb) — **Medium**. Equal transformed prefixes imply balanced interval. Preserve earliest index to maximize distance.

- [Q09 — Subarray Sums Divisible by K (LC 974)](questions/04_modular_prefix_states.ipynb) — **Medium**. Equal remainders imply divisible difference. Count previous equal residue before inserting.

- [Q12 — Range Addition (LC 370)](questions/05_difference_and_event_sweeps.ipynb) — **Medium**. Add v at l, subtract at r+1. Prefix cumulative sum reconstructs coverage.
- [Q13 — Corporate Flight Bookings (LC 1109)](questions/05_difference_and_event_sweeps.ipynb) — **Medium**. Record +seats at first-1 and -seats at last; scan n entries.

- [Q16 — Range Sum Query 2D — Immutable (LC 304)](questions/06_xor_and_rectangle_queries.ipynb) — **Medium**. 2D inclusion-exclusion: subtract top/left, add overlap back.

## 3. Strengthening — 5 questions

- [Q05 — Minimum Penalty for a Shop (LC 2483)](questions/02_prefix_suffix_summaries.ipynb) — **Medium**. At j=0 penalty is total Y; moving close one hour later adds 1 for N or subtracts 1 for Y. Retain earliest strict improvement.

- [Q08 — Binary Subarrays With Sum (LC 930)](questions/03_exact_sum_and_prefix_maps.ipynb) — **Medium**. For binary inputs, exact goal = count at most goal minus count at most goal-1. Each at-most window contributes every valid suffix.

- [Q10 — Continuous Subarray Sum (LC 523)](questions/04_modular_prefix_states.ipynb) — **Medium**. Keep earliest prefix position for each residue. Equal residue with distance>=2 succeeds.

- [Q15 — Car Pooling (LC 1094)](questions/05_difference_and_event_sweeps.ipynb) — **Medium**. Use sorted sparse events, combine same-location net changes before checking capacity.

- [Q14 — XOR Queries of a Subarray (LC 1310)](questions/06_xor_and_rectangle_queries.ipynb) — **Medium**. Prefix XOR cancels common prefixes because x^x=0.

## 4. Advanced / prerequisites — 3 questions

- [Q11 — Make Sum Divisible by P (LC 1590)](questions/04_modular_prefix_states.ipynb) — **Medium**. At prefix r seek earlier residue (r-target)%p. Keep latest position to minimize removed length; reject length n.

- [Q17 — Increment Submatrices by One (LC 2536)](questions/07_rectangle_updates_and_cross_topic.ipynb) — **Medium**. Four corner events per rectangle, then 2D prefix reconstruction.
- [Q18 — Number of Submatrices That Sum to Target (LC 1074)](questions/07_rectangle_updates_and_cross_topic.ipynb) — **Hard**. Fix two row boundaries; accumulate column sums between them. Then count exact-target 1D subarrays via prefix frequencies. Each rectangle has unique row boundaries.

## 5. Connect to Foundations and other patterns

[Arrays](../../01_foundations/02_arrays/README.md) — range conventions and matrix traversal. [Hashing](../../01_foundations/04_hashing/README.md) — frequency maps. [Sliding Window](../03_sliding_window/README.md) — contrast monotone windows with signed exact sums. [Sorting](../01_sorting/README.md) — event sweep and merge-based counting.

## 6. Mastery checklist

Derive half-open and inclusive formulas, explain query-before-insert and earliest/latest positions, prove remainder and XOR cancellation, apply difference events including sentinel boundaries, and trace 2D inclusion-exclusion. Explain why immutable prefix arrays do not support cheap online updates. The [five-section study standard](../../00_guide/dsa_study_format.md) applies throughout.

[Full practice roadmap](questions/README.md) · [Revision](concepts/06_detailed_revision_cheatsheet.ipynb) · [Phase 02](../README.md) · Next: [Binary Search](../05_binary_search/README.md)
