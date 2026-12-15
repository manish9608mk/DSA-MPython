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

## 2. Must-do — 11 questions

- [Q01 — Maximum Sum of K Consecutive Elements](questions/01_fixed_numeric_windows.ipynb) — **Guided**. Keep exact sum of k entries. Subtract outgoing, add incoming; every full window evaluated once.
- [Q02 — Maximum Average Subarray I (LC 643)](questions/01_fixed_numeric_windows.ipynb) — **Easy**. Use rolling sum and divide best by k once. All windows have equal length.
- [Q03 — Number of Sub-arrays of Size K and Average Greater than or Equal to Threshold (LC 1343)](questions/01_fixed_numeric_windows.ipynb) — **Medium**. Maintain rolling sum and count each full window satisfying threshold.

- [Q04 — Maximum Number of Vowels in a Substring of Given Length (LC 1456)](questions/02_fixed_frequency_windows.ipynb) — **Medium**. Maintain number of vowels with one addition and subtraction.
- [Q05 — Find All Anagrams in a String (LC 438)](questions/02_fixed_frequency_windows.ipynb) — **Medium**. Maintain a 26-count array, update entering/leaving indices; compare to target array. Equality of 26 counts proves anagram.

- [Q06 — Max Consecutive Ones III (LC 1004)](questions/03_longest_variable_windows.ipynb) — **Medium**. Expand r, shrink while zeros>k; then update length. Removing left cannot increase zero count.
- [Q07 — Longest Substring Without Repeating Characters (LC 3)](questions/03_longest_variable_windows.ipynb) — **Medium**. Store last seen index. Set l=max(l,last[c]+1), never backward; all active characters unique.
- [Q08 — Fruit Into Baskets (LC 904)](questions/03_longest_variable_windows.ipynb) — **Medium**. Add to frequency map, shrink while >2 keys, delete zeros, then update best.

- [Q09 — Minimum Size Subarray Sum (LC 209)](questions/04_shortest_and_budget_windows.ipynb) — **Medium**. Expand, record every valid length, shrink while sum>=target. Positive values guarantee monotonicity.
- [Q10 — Longest Repeating Character Replacement (LC 424)](questions/04_shortest_and_budget_windows.ipynb) — **Medium**. Expand and shrink while length-max(counts)>k. Remaining interval valid; monotone under deleting characters.

- [Q14 — Subarray Product Less Than K (LC 713)](questions/06_counting_subarrays.ipynb) — **Medium**. Maintain exact product, shrink while >=k. All suffixes ending at r within window are valid, so add r-l+1.

## 3. Strengthening — 3 questions

- [Q11 — Get Equal Substrings Within Budget (LC 1208)](questions/04_shortest_and_budget_windows.ipynb) — **Medium**. Compute entering and leaving costs on demand. Shrink while over budget.

- [Q12 — Permutation in String (LC 567)](questions/05_multiset_matching.ipynb) — **Medium**. Slide a length-k frequency array and stop at equality.

- [Q15 — Count Number of Nice Subarrays (LC 1248)](questions/06_counting_subarrays.ipynb) — **Medium**. Exactly k = atMost(k)-atMost(k-1). Count each valid suffix ending at r in the at-most scan.

## 4. Advanced / prerequisites — 5 questions

- [Q13 — Minimum Window Substring (LC 76)](questions/05_multiset_matching.ipynb) — **Hard**. Expand right, decrease deficit if required, shrink while missing==0. When removing creates a deficit, stop shrinking. Record bounds, slice once.

- [Q16 — Subarrays with K Different Integers (LC 992)](questions/06_counting_subarrays.ipynb) — **Hard**. Subtract atMost(k-1) from atMost(k). Each right endpoint contributes r-l+1 valid suffixes.

- [Q17 — Sliding Window Maximum (LC 239)](questions/07_deque_and_signed_extensions.ipynb) — **Hard**. Maintain decreasing deque of indices; expire out-of-range front; discard dominated back. Front gives maximum.
- [Q18 — Shortest Subarray with Sum at Least K (LC 862)](questions/07_deque_and_signed_extensions.ipynb) — **Hard**. Increasing deque of prefix candidates. Pop qualifying front after recording its length; discard dominated back when new prefix <= old. Then append current index.

- [Q19 — Substring with Concatenation of All Words (LC 30)](questions/08_concatenated_word_windows.ipynb) — **Hard**. For each offset 0..L-1, scan token-sized steps.

## 5. Connect to previous chapters

- [Arrays](../../01_foundations/02_arrays/README.md) — contiguous subarrays and running sums.
- [Strings](../../01_foundations/03_strings/README.md) — character counts and substring contracts.
- [Hashing](../../01_foundations/04_hashing/README.md) — frequency state and exact-count transformations.
- [Two Pointers](../02_two_pointers/README.md) — aggregate pointer movement and invariants.

## 6. Mastery checklist

Explain when a condition is monotone, derive longest versus shortest update timing, count suffixes without enumeration, handle duplicate requirements, and justify deque dominance. Test empty inputs, strict inequalities and signed counterexamples. Use the [agreed five-section study format](../../00_guide/dsa_study_format.md). Each code cell contains its own assertions; run all cells in order with Python 3.10+.

[Full practice roadmap](questions/README.md) · [Revision](concepts/06_detailed_revision_cheatsheet.ipynb) · [Phase 02](../README.md) · Next: [Prefix Sum & Difference Array](../04_prefix_sum_difference_array/README.md)
