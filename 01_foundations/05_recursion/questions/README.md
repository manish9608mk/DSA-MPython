# Recursion — practice roadmap and checklist

**28 questions · 7 practice notebooks · 86 numbered implementations.** Each question follows the same five-section format as Arrays, Strings and Hashing. Slow baselines are for small examples only.

[Concept roadmap](../README.md) · [Repository study standard](../../../00_guide/dsa_study_format.md)

## Stage A — 19 must-do questions

### Number recursion

- [ ] [Q01 — Factorial](01_number_recursion.ipynb) — Understand base 0 and return unwinding.
- [ ] [Q02 — Sum of digits](01_number_recursion.ipynb) — Reduce by decimal digit.
- [ ] [Q03 — Count zero digits](01_number_recursion.ipynb) — Handle zero without an extra leading digit.
- [ ] [Q04 — Greatest Common Divisor](01_number_recursion.ipynb) — Prove Euclid's decreasing remainder.

### Linear array/string recursion

- [ ] [Q05 — Sum of an array](02_linear_array_and_string_recursion.ipynb) — Avoid recursive slice copies.
- [ ] [Q06 — Check sorted array](02_linear_array_and_string_recursion.ipynb) — Short-circuit on invalid adjacency.
- [ ] [Q07 — First and last occurrence](02_linear_array_and_string_recursion.ipynb) — Use opposite search directions.
- [ ] [Q08 — Exact palindrome check](02_linear_array_and_string_recursion.ipynb) — Narrow two endpoints.
- [ ] [Q09 — Reverse character list in place \(LC 344\)](03_unwinding_and_nested_structures.ipynb) — Mutate shared list safely.

### Nested structures

- [ ] [Q11 — Nested list sum](03_unwinding_and_nested_structures.ipynb) — Visit nested leaves without materializing output.
- [ ] [Q12 — Flatten nested list](03_unwinding_and_nested_structures.ipynb) — Use iterator frames for deep nesting.

### Halving

- [ ] [Q13 — Binary Search \(LC 704\)](04_halving_and_search.ipynb) — Maintain a half-open search interval.
- [ ] [Q14 — Pow\(x,n\) \(LC 50\)](04_halving_and_search.ipynb) — Compute the half power only once.

### Memoization and branching

- [ ] [Q19 — Fibonacci Number \(LC 509\)](05_divide_and_conquer_and_memoization.ipynb) — Recognize overlapping states and fast doubling.
- [ ] [Q20 — Climbing Stairs \(LC 70 — DP preview\)](05_divide_and_conquer_and_memoization.ipynb) — Derive disjoint choices and base counts.
- [ ] [Q21 — Generate binary strings](06_branching_and_generation.ipynb) — Generate all binary decisions.
- [ ] [Q22 — Subsets \(LC 78\)](06_branching_and_generation.ipynb) — Copy paths at leaves.
- [ ] [Q23 — Permutations \(LC 46\)](06_branching_and_generation.ipynb) — Choose unused elements and undo choices.
- [ ] [Q24 — Tower of Hanoi](06_branching_and_generation.ipynb) — Trace two recursive calls with pending work.

## Stage B — 5 strengthening questions

### Stack unwinding and bit patterns

- [ ] [Q10 — Reverse a stack using recursion](03_unwinding_and_nested_structures.ipynb) — Separate restricted stack operations from indexing.
- [ ] [Q15 — Power of Two \(LC 231\)](04_halving_and_search.ipynb) — Compare recursion with bitwise invariants.

### Divide and conquer

- [ ] [Q16 — Merge Sort \(LC 912 — sorting preview\)](04_halving_and_search.ipynb) — Split and merge sorted halves.
- [ ] [Q17 — Maximum Subarray \(LC 53 — divide-and-conquer revision\)](05_divide_and_conquer_and_memoization.ipynb) — Combine segment summaries.
- [ ] [Q18 — Majority Element \(LC 169 — divide-and-conquer revision\)](05_divide_and_conquer_and_memoization.ipynb) — Find and verify half candidates.

## Stage C — 4 cross-topic applications

### Backtracking

- [ ] [Q25 — Generate Parentheses \(LC 22\)](07_cross_topic_recursion.ipynb) — Prune invalid prefixes.
- [ ] [Q26 — Combination Sum \(LC 39\)](07_cross_topic_recursion.ipynb) — Guarantee progress and unique combinations.

### Binary trees

- [ ] [Q27 — Maximum Depth of Binary Tree \(LC 104\)](07_cross_topic_recursion.ipynb) — Combine child depths.

### Interval recursion / DP

- [ ] [Q28 — Different Ways to Add Parentheses \(LC 241\)](07_cross_topic_recursion.ipynb) — Cache interval results without losing multiplicity.

Do not memorize solutions. For each question, state the recursive contract, base, decreasing measure, combine step, total work and maximum stack depth. Attempt independently before reading code. Run the provided assertions and add edge cases. If a question revisits an earlier chapter, focus on the recursive reasoning and its iterative trade-off.

[Revision cheat sheet](../concepts/07_detailed_revision_cheatsheet.ipynb)
