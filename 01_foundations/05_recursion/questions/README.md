# Recursion — practice roadmap

[Back to Recursion concept roadmap](../README.md)

## Must-do

### 1. Number recursion

Read concept notebook(s) 00, 01 first.

- [Q01 — Factorial](01_number_recursion.ipynb) — Understand base 0 and return unwinding.
- [Q02 — Sum of digits](01_number_recursion.ipynb) — Reduce by decimal digit.
- [Q03 — Count zero digits](01_number_recursion.ipynb) — Handle zero without an extra leading digit.
- [Q04 — Greatest Common Divisor](01_number_recursion.ipynb) — Prove Euclid's decreasing remainder.

### 2. Linear array/string recursion

Read concept notebook(s) 00, 01 first.

- [Q05 — Sum of an array](02_linear_array_and_string_recursion.ipynb) — Avoid recursive slice copies.
- [Q06 — Check sorted array](02_linear_array_and_string_recursion.ipynb) — Short-circuit on invalid adjacency.
- [Q07 — First and last occurrence](02_linear_array_and_string_recursion.ipynb) — Use opposite search directions.
- [Q08 — Exact palindrome check](02_linear_array_and_string_recursion.ipynb) — Narrow two endpoints.
- [Q09 — Reverse character list in place (LC 344)](03_unwinding_and_nested_structures.ipynb) — Mutate shared list safely.

### 3. Structural recursion and nested data

Read concept notebook(s) 02 first.

- [Q11 — Nested list sum](03_unwinding_and_nested_structures.ipynb) — Visit nested leaves without materializing output.
- [Q12 — Flatten nested list](03_unwinding_and_nested_structures.ipynb) — Use iterator frames for deep nesting.

### 4. Halving and decreasing state

Read concept notebook(s) 03, 04 first.

- [Q13 — Binary Search (LC 704)](04_halving_and_search.ipynb) — Maintain a half-open search interval.
- [Q14 — Pow(x,n) (LC 50)](04_halving_and_search.ipynb) — Compute the half power only once.

### 5. Memoization and overlapping states

Read concept notebook(s) 03, 05 first.

- [Q19 — Fibonacci Number (LC 509)](05_divide_and_conquer_and_memoization.ipynb) — Recognize overlapping states and fast doubling.
- [Q20 — Climbing Stairs (LC 70 — DP preview)](05_divide_and_conquer_and_memoization.ipynb) — Derive disjoint choices and base counts.

### 6. Branching and recursive choices

Read concept notebook(s) 03, 06 first.

- [Q21 — Generate binary strings](06_branching_and_generation.ipynb) — Generate all binary decisions.
- [Q22 — Subsets (LC 78)](06_branching_and_generation.ipynb) — Copy paths at leaves.
- [Q23 — Permutations (LC 46)](06_branching_and_generation.ipynb) — Choose unused elements and undo choices.
- [Q24 — Tower of Hanoi](06_branching_and_generation.ipynb) — Trace two recursive calls with pending work.

## Strengthening

### 1. Stack unwinding

Read concept notebook(s) 02 first.

- [Q10 — Reverse a stack using recursion](03_unwinding_and_nested_structures.ipynb) — Separate restricted stack operations from indexing. Separate restricted stack operations from indexing. Review concept 02.

### 2. Bit patterns

Read concept notebook(s) 04 first.

- [Q15 — Power of Two (LC 231)](04_halving_and_search.ipynb) — Compare recursion with bitwise invariants. Compare recursion with bitwise invariants. Review concept 04.

### 3. Divide and conquer

Read concept notebook(s) 03, 04 first.

- [Q16 — Merge Sort (LC 912 — sorting preview)](04_halving_and_search.ipynb) — Split and merge sorted halves. Split and merge sorted halves. Review concept 03, 04.
- [Q17 — Maximum Subarray (LC 53 — divide-and-conquer revision)](05_divide_and_conquer_and_memoization.ipynb) — Combine segment summaries. Combine segment summaries. Review concept 03, 04.
- [Q18 — Majority Element (LC 169 — divide-and-conquer revision)](05_divide_and_conquer_and_memoization.ipynb) — Find and verify half candidates. Find and verify half candidates. Review concept 03, 04.

## Advanced / prerequisites

### 1. Backtracking

Read concept notebook(s) 06 first.

- [Q25 — Generate Parentheses (LC 22)](07_cross_topic_recursion.ipynb) — Prune invalid prefixes.
- [Q26 — Combination Sum (LC 39)](07_cross_topic_recursion.ipynb) — Guarantee progress and unique combinations.

### 2. Binary Trees

Read concept notebook(s) 02 first.

- [Q27 — Maximum Depth of Binary Tree (LC 104)](07_cross_topic_recursion.ipynb) — Combine child depths. Binary Trees — Combine child depths.

### 3. Interval recursion / Dynamic Programming

Read concept notebook(s) 05 first.

- [Q28 — Different Ways to Add Parentheses (LC 241)](07_cross_topic_recursion.ipynb) — Cache interval results without losing multiplicity. Interval recursion / Dynamic Programming — Cache interval results without losing multiplicity.

[Revision cheat sheet](../concepts/07_detailed_revision_cheatsheet.ipynb) · [Full concept roadmap](../README.md) · [Repository study standard](../../../00_guide/dsa_study_format.md)