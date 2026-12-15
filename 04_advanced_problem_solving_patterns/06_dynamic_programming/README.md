# Dynamic Programming in Python — DSA learning roadmap

**11 concept/revision notebooks · 11 practice notebooks · 32 question entries.**

Prerequisites: Recursion, Arrays, Hashing, Backtracking, Binary Search and Bit Manipulation. Study state definition, recurrence, memoization, tabulation and safe compression.

## 1. Concept study order

- [00 beginner foundations](concepts/00_beginner_foundations.ipynb)
- [01 dp fundamentals](concepts/01_dp_fundamentals.ipynb)
- [02 1d dp problems](concepts/02_1d_dp_problems.ipynb)
- [03 knapsack family](concepts/03_knapsack_family.ipynb)
- [04 string dp](concepts/04_string_dp.ipynb)
- [05 grid dp](concepts/05_grid_dp.ipynb)
- [06 interval dp and partitions](concepts/06_interval_dp_and_partitions.ipynb)
- [07 state machine dp stocks](concepts/07_state_machine_dp_stocks.ipynb)
- [08 bitmask digit dp and optimization](concepts/08_bitmask_digit_dp_and_optimization.ipynb)
- [09 dp patterns](concepts/09_dp_patterns.ipynb)
- [99 detailed revision cheatsheet](concepts/10_detailed_revision_cheatsheet.ipynb)

## 2. Must-do — 8 questions

- [Q01 — Climbing Stairs (LC 70)](questions/01_linear_dp.ipynb) — **Easy**. Last move is uniquely 1 or 2 steps, so ways[i]=ways[i-1]+ways[i-2]; keep two preceding values.
- [Q02 — House Robber (LC 198)](questions/01_linear_dp.ipynb) — **Medium**. For each house either skip it or take it and skip its neighbor; maintain best prefixes of lengths i-1 and i-2.
- [Q03 — Decode Ways (LC 91)](questions/01_linear_dp.ipynb) — **Medium**. Count valid last one-digit and two-digit tokens separately; these cases are disjoint.
- [Q05 — Partition Equal Subset Sum (LC 416)](questions/02_knapsack_and_counts.ipynb) — **Medium**. If sum even, target half. Descending capacity updates ensure each item is used at most once.
- [Q06 — Coin Change (LC 322)](questions/02_knapsack_and_counts.ipynb) — **Medium**. For every amount x, choose the final coin c and use optimal answer for x-c. Initialize unreachable to infinity.
- [Q09 — Longest Common Subsequence (LC 1143)](questions/03_string_dp.ipynb) — **Medium**. If final characters match, extend optimal shorter prefixes; otherwise discard one final character. Keep previous and current rows.
- [Q12 — Unique Paths (LC 62)](questions/04_grid_dp.ipynb) — **Medium**. Each path enters cell from above or left; one-dimensional array retains above before adding left.
- [Q13 — Minimum Path Sum (LC 64)](questions/04_grid_dp.ipynb) — **Medium**. dp[j] stores prior row cost until overwritten; min(above,left)+cell is current optimal.

## 3. Strengthening — 12 questions

- [Q04 — Longest Increasing Subsequence (LC 300)](questions/01_linear_dp.ipynb) — **Medium**. tails[l-1] is smallest possible last value of an increasing subsequence of length l. Replace first tail >=x using lower bound; append if none.
- [Q07 — Coin Change II (LC 518)](questions/02_knapsack_and_counts.ipynb) — **Medium**. Process coins outside and ascending amounts inside. After processing coin c, dp[x] counts combinations using only processed denominations.
- [Q08 — Target Sum (LC 494)](questions/02_knapsack_and_counts.ipynb) — **Medium**. Track counts of reachable totals in a fresh dictionary each round; equal totals aggregate and zero creates two choices.
- [Q10 — Edit Distance (LC 72)](questions/03_string_dp.ipynb) — **Medium**. At mismatching ends choose min of delete, insert, replace plus one; matching ends carry diagonal answer. Base empty-prefix distance is other prefix length.
- [Q14 — Maximal Square (LC 221)](questions/04_grid_dp.ipynb) — **Medium**. Largest square ending at (i,j) has side 1+min(top,left,diagonal) if cell is1; otherwise zero.
- [Q16 — Best Time to Buy and Sell Stock with Cooldown (LC 309)](questions/05_interval_and_state_machine.ipynb) — **Medium**. Maintain hold, sold today, and rest states. Compute all next states from old values; buying only from rest enforces cooldown.

- [Q19 — Word Break (LC 139)](questions/07_partition_and_circular_dp.ipynb) — **Medium**. Bottom-up reachability: reachable[0]=True, and reachable[j] is true iff a reachable prefix ends at i and a word matches s[i:j].
- [Q20 — House Robber II (LC 213)](questions/07_partition_and_circular_dp.ipynb) — **Medium**. Every legal selection excludes at least one endpoint.
- [Q22 — Unique Paths II (LC 63)](questions/08_grid_and_dag_dp.ipynb) — **Medium**. Compress to one row: before update d[j] is above, d[j-1] is current left.
- [Q25 — Interleaving String (LC 97)](questions/09_string_dp_extensions.ipynb) — **Medium**. Prefix DP: d[i][j] true iff a matching last char can be taken from a reachable predecessor (i-1,j) or (i,j-1).
- [Q27 — Longest Palindromic Subsequence (LC 516)](questions/09_string_dp_extensions.ipynb) — **Medium**. Compress interval DP to one row: scan l descending and r ascending.

- [Q30 — Best Time to Buy and Sell Stock with Transaction Fee (LC 714)](questions/10_stock_state_machine_extensions.ipynb) — **Medium**. Maintain cash and hold: cash=max(oldCash,oldHold+price-fee); hold=max(oldHold,oldCash-price).

## 4. Advanced / prerequisites — 12 questions

- [Q11 — Distinct Subsequences (LC 115)](questions/03_string_dp.ipynb) — **Hard**. dp[j] counts ways to form first j target characters. On matching new source character update j descending, preventing reuse of that source position.
- [Q15 — Burst Balloons (LC 312)](questions/05_interval_and_state_machine.ipynb) — **Hard**. Choose last removed balloon in interval (l,r); boundaries remain present, making left and right subproblems independent.
- [Q17 — Partition to K Equal Sum Subsets (LC 698)](questions/06_bitmask_and_digit_dp.ipynb) — **Medium**. For each used-index mask keep current bucket sum modulo target, or -1 if unreachable. Total sum of selected items fixes the remainder, so one remainder per mask suffices.
- [Q18 — Numbers At Most N Given Digit Set (LC 902)](questions/06_bitmask_and_digit_dp.ipynb) — **Hard**. For equal length, walk N left to right. Count allowed digits smaller than current times all suffix possibilities; continue only if equal digit allowed.

- [Q21 — Palindrome Partitioning II (LC 132)](questions/07_partition_and_circular_dp.ipynb) — **Hard**. Expand around every center in increasing center order, updating cuts[r+1] from cuts[l]+1 whenever s[l:r+1] is palindrome.
- [Q23 — Longest Increasing Path in a Matrix (LC 329)](questions/08_grid_and_dag_dp.ipynb) — **Hard**. Topological layers: orient edges from smaller to larger values.
- [Q24 — Dungeon Game (LC 174)](questions/08_grid_and_dag_dp.ipynb) — **Hard**. Keep one row, scan bottom-up and right-to-left.
- [Q26 — Regular Expression Matching (LC 10)](questions/09_string_dp_extensions.ipynb) — **Hard**. Bottom-up prefix table: for '*', use d[i][j-2] (zero occurrences) or matching atom and d[i-1][j] (one more).

- [Q28 — Best Time to Buy and Sell Stock III (LC 123)](questions/10_stock_state_machine_extensions.ipynb) — **Hard**. Four states b1,s1,b2,s2 track maximum net value after at most the corresponding actions.
- [Q29 — Best Time to Buy and Sell Stock IV (LC 188)](questions/10_stock_state_machine_extensions.ipynb) — **Hard**. Rolling cash[t], hold[t] use previous-day values; buy from cash[t-1], sell from hold[t].
- [Q31 — Maximum Profit in Job Scheduling (LC 1235)](questions/11_scheduling_and_bitmask_search.ipynb) — **Hard**. Binary search last compatible finish.
- [Q32 — Shortest Path Visiting All Nodes (LC 847)](questions/11_scheduling_and_bitmask_search.ipynb) — **Hard**. Multi-source BFS starts every singleton state at distance0.

## 5. Mastery checklist

Explain state, recurrence, base cases, evaluation order and complexity. Derive 0/1 versus unbounded loop order, exact counting, string prefix states, grid dependencies, interval split order, stock transitions and bitmask sufficiency.

[Practice roadmap](questions/README.md) · [Revision](concepts/10_detailed_revision_cheatsheet.ipynb) · [Study format](../../00_guide/dsa_study_format.md) · [Phase 04](../README.md)
