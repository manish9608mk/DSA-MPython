# Sliding Window — practice

[Concept roadmap](../README.md) · [Revision](../concepts/06_detailed_revision_cheatsheet.ipynb)

Read the indicated concept, attempt independently, then compare approaches and run tests. Stage C includes prefix sums and deque prerequisites.

## Stage A — 11 must-do questions

### Fixed-length numerical windows

Read [concept 01](../concepts/01_fixed_size_windows.ipynb) first.

- [Q01 — Maximum Sum of K Consecutive Elements](01_fixed_numeric_windows.ipynb) — **Guided**. Keep exact sum of k entries. Subtract outgoing, add incoming; every full window evaluated once.
- [Q02 — Maximum Average Subarray I (LC 643)](01_fixed_numeric_windows.ipynb) — **Easy**. Use rolling sum and divide best by k once. All windows have equal length.
- [Q03 — Number of Sub-arrays of Size K and Average Greater than or Equal to Threshold (LC 1343)](01_fixed_numeric_windows.ipynb) — **Medium**. Maintain rolling sum and count each full window satisfying threshold.

### Fixed-length frequency windows

Read [concept 01](../concepts/01_fixed_size_windows.ipynb) first.

- [Q04 — Maximum Number of Vowels in a Substring of Given Length (LC 1456)](02_fixed_frequency_windows.ipynb) — **Medium**. Maintain number of vowels with one addition and subtraction.
- [Q05 — Find All Anagrams in a String (LC 438)](02_fixed_frequency_windows.ipynb) — **Medium**. Maintain a 26-count array, update entering/leaving indices; compare to target array. Equality of 26 counts proves anagram.

### Longest valid windows

Read [concept 02](../concepts/02_variable_windows_and_monotonicity.ipynb) first.

- [Q06 — Max Consecutive Ones III (LC 1004)](03_longest_variable_windows.ipynb) — **Medium**. Expand r, shrink while zeros>k; then update length. Removing left cannot increase zero count.
- [Q07 — Longest Substring Without Repeating Characters (LC 3)](03_longest_variable_windows.ipynb) — **Medium**. Store last seen index. Set l=max(l,last[c]+1), never backward; all active characters unique.
- [Q08 — Fruit Into Baskets (LC 904)](03_longest_variable_windows.ipynb) — **Medium**. Add to frequency map, shrink while >2 keys, delete zeros, then update best.

### Shortest valid and replacement-budget windows

Read [concept 02](../concepts/02_variable_windows_and_monotonicity.ipynb) first.

- [Q09 — Minimum Size Subarray Sum (LC 209)](04_shortest_and_budget_windows.ipynb) — **Medium**. Expand, record every valid length, shrink while sum>=target. Positive values guarantee monotonicity.
- [Q10 — Longest Repeating Character Replacement (LC 424)](04_shortest_and_budget_windows.ipynb) — **Medium**. Expand and shrink while length-max(counts)>k. Remaining interval valid; monotone under deleting characters.

### Count valid windows rather than enumerate

Read [concept 04](../concepts/04_counting_windows_and_exactly_k.ipynb) first.

- [Q14 — Subarray Product Less Than K (LC 713)](06_counting_subarrays.ipynb) — **Medium**. Maintain exact product, shrink while >=k. All suffixes ending at r within window are valid, so add r-l+1.

## Stage B — 3 strengthening questions

### Shortest valid and replacement-budget windows

Read [concept 02](../concepts/02_variable_windows_and_monotonicity.ipynb) first.

- [Q11 — Get Equal Substrings Within Budget (LC 1208)](04_shortest_and_budget_windows.ipynb) — **Medium**. Compute entering and leaving costs on demand. Shrink while over budget.

### Permutation and minimum multiset cover

Read [concept 03](../concepts/03_frequency_and_distinct_windows.ipynb) first.

- [Q12 — Permutation in String (LC 567)](05_multiset_matching.ipynb) — **Medium**. Slide a length-k frequency array and stop at equality.

### Count valid windows rather than enumerate

Read [concept 04](../concepts/04_counting_windows_and_exactly_k.ipynb) first.

- [Q15 — Count Number of Nice Subarrays (LC 1248)](06_counting_subarrays.ipynb) — **Medium**. Exactly k = atMost(k)-atMost(k-1). Count each valid suffix ending at r in the at-most scan.

## Stage C — 5 prerequisite-based applications

### Permutation and minimum multiset cover

Read [concept 03](../concepts/03_frequency_and_distinct_windows.ipynb) first.

- [Q13 — Minimum Window Substring (LC 76)](05_multiset_matching.ipynb) — **Hard**. Expand right, decrease deficit if required, shrink while missing==0. When removing creates a deficit, stop shrinking. Record bounds, slice once.

### Count valid windows rather than enumerate

Read [concept 04](../concepts/04_counting_windows_and_exactly_k.ipynb) first.

- [Q16 — Subarrays with K Different Integers (LC 992)](06_counting_subarrays.ipynb) — **Hard**. Subtract atMost(k-1) from atMost(k). Each right endpoint contributes r-l+1 valid suffixes.

### Deque and prefix-sum applications

Read [concept 05](../concepts/05_monotonic_deque_and_advanced_windows.ipynb) first.

- [Q17 — Sliding Window Maximum (LC 239)](07_deque_and_signed_extensions.ipynb) — **Hard**. Maintain decreasing deque of indices; expire out-of-range front; discard dominated back. Front gives maximum.
- [Q18 — Shortest Subarray with Sum at Least K (LC 862)](07_deque_and_signed_extensions.ipynb) — **Hard**. Increasing deque of prefix candidates. Pop qualifying front after recording its length; discard dominated back when new prefix <= old. Then append current index.

### Additional practice

- [Q19 — Substring with Concatenation of All Words (LC 30)](08_concatenated_word_windows.ipynb) — **Hard**. For each offset 0..L-1, scan token-sized steps. [Concept](../concepts/03_frequency_and_distinct_windows.ipynb).

[Study format](../../../00_guide/dsa_study_format.md) · [Back to chapter](../README.md)
