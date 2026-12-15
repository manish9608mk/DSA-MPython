# Prefix Sum & Difference Array — practice

[Concept roadmap](../README.md) · [Revision](../concepts/06_detailed_revision_cheatsheet.ipynb)

Attempt independently, trace the prefix or event invariant and run the shared tests.

## Stage A — 10 must-do questions

### Running totals and immutable range queries

Read [concept 00](../concepts/00_prefix_sum_and_python_basics.ipynb) first.

- [Q01 — Running Sum of 1d Array (LC 1480)](01_running_totals_and_static_queries.ipynb) — **Easy**. Maintain total of processed elements; append it after adding each value.
- [Q02 — Range Sum Query — Immutable (LC 303)](01_running_totals_and_static_queries.ipynb) — **Easy**. Store P[0]=0 and P[i+1]=P[i]+a[i]. Subtract P[l] from P[r+1].
- [Q03 — Find Pivot Index (LC 724)](01_running_totals_and_static_queries.ipynb) — **Easy**. Grand total minus left total minus current gives right sum. Update left after testing.

### Prefix/suffix summaries

Read [concept 01](../concepts/01_range_queries_and_prefix_suffix.ipynb) first.

- [Q04 — Product of Array Except Self (LC 238)](02_prefix_suffix_summaries.ipynb) — **Medium**. Store prefix products directly in output, multiply by rolling suffix in reverse.

### Exact sum and transformed prefix maps

Read [concept 02](../concepts/02_prefix_hashing_exact_subarrays.ipynb) first.

- [Q06 — Subarray Sum Equals K (LC 560)](03_exact_sum_and_prefix_maps.ipynb) — **Medium**. For current prefix p, count earlier p-k values. Seed empty prefix; query before insert.
- [Q07 — Contiguous Array (LC 525)](03_exact_sum_and_prefix_maps.ipynb) — **Medium**. Equal transformed prefixes imply balanced interval. Preserve earliest index to maximize distance.

### Modulo prefix states

Read [concept 03](../concepts/03_modulo_xor_and_state_transforms.ipynb) first.

- [Q09 — Subarray Sums Divisible by K (LC 974)](04_modular_prefix_states.ipynb) — **Medium**. Equal remainders imply divisible difference. Count previous equal residue before inserting.

### Offline range updates and boundary events

Read [concept 04](../concepts/04_difference_array_and_range_updates.ipynb) first.

- [Q12 — Range Addition (LC 370)](05_difference_and_event_sweeps.ipynb) — **Medium**. Add v at l, subtract at r+1. Prefix cumulative sum reconstructs coverage.
- [Q13 — Corporate Flight Bookings (LC 1109)](05_difference_and_event_sweeps.ipynb) — **Medium**. Record +seats at first-1 and -seats at last; scan n entries.

### XOR and rectangle queries

Read [concept 05](../concepts/05_two_dimensional_prefix_and_difference.ipynb) first.

- [Q16 — Range Sum Query 2D — Immutable (LC 304)](06_xor_and_rectangle_queries.ipynb) — **Medium**. 2D inclusion-exclusion: subtract top/left, add overlap back.

## Stage B — 5 strengthening questions

### Prefix/suffix summaries

Read [concept 01](../concepts/01_range_queries_and_prefix_suffix.ipynb) first.

- [Q05 — Minimum Penalty for a Shop (LC 2483)](02_prefix_suffix_summaries.ipynb) — **Medium**. At j=0 penalty is total Y; moving close one hour later adds 1 for N or subtracts 1 for Y. Retain earliest strict improvement.

### Exact sum and transformed prefix maps

Read [concept 02](../concepts/02_prefix_hashing_exact_subarrays.ipynb) first.

- [Q08 — Binary Subarrays With Sum (LC 930)](03_exact_sum_and_prefix_maps.ipynb) — **Medium**. For binary inputs, exact goal = count at most goal minus count at most goal-1. Each at-most window contributes every valid suffix.

### Modulo prefix states

Read [concept 03](../concepts/03_modulo_xor_and_state_transforms.ipynb) first.

- [Q10 — Continuous Subarray Sum (LC 523)](04_modular_prefix_states.ipynb) — **Medium**. Keep earliest prefix position for each residue. Equal residue with distance>=2 succeeds.

### Offline range updates and boundary events

Read [concept 04](../concepts/04_difference_array_and_range_updates.ipynb) first.

- [Q15 — Car Pooling (LC 1094)](05_difference_and_event_sweeps.ipynb) — **Medium**. Use sorted sparse events, combine same-location net changes before checking capacity.

### XOR and rectangle queries

Read [concept 03](../concepts/03_modulo_xor_and_state_transforms.ipynb) first. Also review [XOR prefix](../concepts/03_modulo_xor_and_state_transforms.ipynb).

- [Q14 — XOR Queries of a Subarray (LC 1310)](06_xor_and_rectangle_queries.ipynb) — **Medium**. Prefix XOR cancels common prefixes because x^x=0.

## Stage C — 3 prerequisite-based applications

### Modulo prefix states

Read [concept 03](../concepts/03_modulo_xor_and_state_transforms.ipynb) first.

- [Q11 — Make Sum Divisible by P (LC 1590)](04_modular_prefix_states.ipynb) — **Medium**. At prefix r seek earlier residue (r-target)%p. Keep latest position to minimize removed length; reject length n.

### Rectangle updates and advanced counting

Read [concept 05](../concepts/05_two_dimensional_prefix_and_difference.ipynb) first.

- [Q17 — Increment Submatrices by One (LC 2536)](07_rectangle_updates_and_cross_topic.ipynb) — **Medium**. Four corner events per rectangle, then 2D prefix reconstruction.
- [Q18 — Number of Submatrices That Sum to Target (LC 1074)](07_rectangle_updates_and_cross_topic.ipynb) — **Hard**. Fix two row boundaries; accumulate column sums between them. Then count exact-target 1D subarrays via prefix frequencies. Each rectangle has unique row boundaries.

[Study standard](../../../00_guide/dsa_study_format.md) · [Back to chapter](../README.md)
