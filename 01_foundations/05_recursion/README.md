# Recursion in Python — DSA learning roadmap

## 1. Concept study order

| Order | Notebook | What to learn |
|---|---|---|
| 00 | [recursion and python basics](concepts/00_recursion_and_python_basics.ipynb) | Start from zero: functions, contracts, base cases, progress, call-stack diagrams, induction, return conventions and basic drills. |
| 01 | [linear recursion and state](concepts/01_linear_recursion_and_state.ipynb) | Digit reduction, parameters, return values, head/tail recursion, index-based calls, slicing costs, all occurrences and two-pointer recursion. |
| 02 | [call stack unwinding and nested data](concepts/02_call_stack_unwinding_and_nested_data.ipynb) | Pending work, stack reversal, shared state, explicit iterator/frame stacks, debugging, mutual recursion and structural DFS preview. |
| 03 | [recursion trees and complexity](concepts/03_recursion_trees_and_complexity.ipynb) | Count calls vs maximum depth, solve recurrence relations by levels, Master theorem, worked complexity examples and output-sensitive analysis. |
| 04 | [halving and divide and conquer](concepts/04_halving_and_divide_and_conquer.ipynb) | Binary search, fast exponentiation, merge sort, segment summaries, combine-step derivation and Karatsuba preview. |
| 05 | [memoization and dynamic programming bridge](concepts/05_memoization_and_dynamic_programming_bridge.ipynb) | Repeated states, manual dictionary, cache decorators, top-down vs bottom-up, rolling variables and Fibonacci fast doubling. |
| 06 | [branching recursion and backtracking bridge](concepts/06_branching_recursion_and_backtracking_bridge.ipynb) | Take/skip, permutations, fixed-size combinations, existence/count/enumeration, signed subsequence sums, pruning, path restoration and Hanoi. |
| 07 | [detailed revision cheatsheet](concepts/07_detailed_revision_cheatsheet.ipynb) | Recursion templates, base/return table, correctness proof, recurrence shortcuts, debugging checklist and final self-test. |

Study 00 and 01 first. Trace calls on paper before running the examples. Read 02 to understand pending work and nested data, then 03 before analyzing divide-and-conquer, memoization and branching in 04–06. Use 07 for revision after practice. All examples use Python's standard library. Karatsuba, trampolines and fast doubling are optional extensions on the first pass.

## 2. Must-do questions — 19

| Group | Questions in recommended order | Skill |
|---|---|---|
| Number recursion (concept 00, 01) | [Q01 — Factorial](questions/01_number_recursion.ipynb); [Q02 — Sum of digits](questions/01_number_recursion.ipynb); [Q03 — Count zero digits](questions/01_number_recursion.ipynb); [Q04 — Greatest Common Divisor](questions/01_number_recursion.ipynb) | Understand base 0 and return unwinding. Reduce by decimal digit. Handle zero without an extra leading digit. Prove Euclid's decreasing remainder. |
| Linear array/string recursion (concept 00, 01) | [Q05 — Sum of an array](questions/02_linear_array_and_string_recursion.ipynb); [Q06 — Check sorted array](questions/02_linear_array_and_string_recursion.ipynb); [Q07 — First and last occurrence](questions/02_linear_array_and_string_recursion.ipynb); [Q08 — Exact palindrome check](questions/02_linear_array_and_string_recursion.ipynb); [Q09 — Reverse character list in place (LC 344)](questions/03_unwinding_and_nested_structures.ipynb) | Avoid recursive slice copies. Short-circuit on invalid adjacency. Use opposite search directions. Narrow two endpoints. Mutate shared list safely. |
| Structural recursion and nested data (concept 02) | [Q11 — Nested list sum](questions/03_unwinding_and_nested_structures.ipynb); [Q12 — Flatten nested list](questions/03_unwinding_and_nested_structures.ipynb) | Visit nested leaves without materializing output. Use iterator frames for deep nesting. |
| Halving and decreasing state (concept 03, 04) | [Q13 — Binary Search (LC 704)](questions/04_halving_and_search.ipynb); [Q14 — Pow(x,n) (LC 50)](questions/04_halving_and_search.ipynb) | Maintain a half-open search interval. Compute the half power only once. |
| Memoization and overlapping states (concept 03, 05) | [Q19 — Fibonacci Number (LC 509)](questions/05_divide_and_conquer_and_memoization.ipynb); [Q20 — Climbing Stairs (LC 70 — DP preview)](questions/05_divide_and_conquer_and_memoization.ipynb) | Recognize overlapping states and fast doubling. Derive disjoint choices and base counts. |
| Branching and recursive choices (concept 03, 06) | [Q21 — Generate binary strings](questions/06_branching_and_generation.ipynb); [Q22 — Subsets (LC 78)](questions/06_branching_and_generation.ipynb); [Q23 — Permutations (LC 46)](questions/06_branching_and_generation.ipynb); [Q24 — Tower of Hanoi](questions/06_branching_and_generation.ipynb) | Generate all binary decisions. Copy paths at leaves. Choose unused elements and undo choices. Trace two recursive calls with pending work. |

## 3. Strengthen your foundation — 5 more

- [Q10 — Reverse a stack using recursion](questions/03_unwinding_and_nested_structures.ipynb) — Separate restricted stack operations from indexing. Review concept 02.
- [Q15 — Power of Two (LC 231)](questions/04_halving_and_search.ipynb) — Compare recursion with bitwise invariants. Review concept 04.
- [Q16 — Merge Sort (LC 912 — sorting preview)](questions/04_halving_and_search.ipynb) — Split and merge sorted halves. Review concept 03, 04.
- [Q17 — Maximum Subarray (LC 53 — divide-and-conquer revision)](questions/05_divide_and_conquer_and_memoization.ipynb) — Combine segment summaries. Review concept 03, 04.
- [Q18 — Majority Element (LC 169 — divide-and-conquer revision)](questions/05_divide_and_conquer_and_memoization.ipynb) — Find and verify half candidates. Review concept 03, 04.

## 4. Later interview applications — 4

| Prerequisite | Questions to revisit | Skill |
|---|---|---|
| Backtracking | [Q25 — Generate Parentheses (LC 22)](questions/07_cross_topic_recursion.ipynb); [Q26 — Combination Sum (LC 39)](questions/07_cross_topic_recursion.ipynb) | Prune invalid prefixes. Guarantee progress and unique combinations. |
| Binary Trees | [Q27 — Maximum Depth of Binary Tree (LC 104)](questions/07_cross_topic_recursion.ipynb) | Combine child depths. |
| Interval recursion / Dynamic Programming | [Q28 — Different Ways to Add Parentheses (LC 241)](questions/07_cross_topic_recursion.ipynb) | Cache interval results without losing multiplicity. |

These are previews, not prerequisites for finishing the Recursion foundation. Revisit them after the corresponding dedicated chapters. Merge sort, binary search, maximum subarray and majority element intentionally revisit other topics from a recursive perspective; focus on deriving the recurrence rather than memorizing duplicate code.

## 5. How to know that you understand recursion

- Can you write a recursive contract, select the correct base case, prove progress, and explain why combining smaller answers is correct?
- Can you trace call entry and return, distinguish head/tail recursion, avoid missing returns and unnecessary slicing, and compare recursion with loops in Python?
- Can you derive total work and maximum live stack depth separately, including temporary data, caching and output?
- Can you convert a linear recursion to a loop and a structural recursion to an explicit stack?
- Can you implement take/skip recursion, count valid branches, short-circuit existence checks, generate combinations, and restore a shared path correctly?
- Can you explain why Fibonacci benefits from memoization, why merge sort does not normally need it, and how to convert a recurrence to bottom-up evaluation?
- Can you solve 10–15 unseen problems using these patterns without reading the solution first?

First finish the 19 must-do and 5 strengthening questions. Each question has all meaningful approaches in one code cell, shared assertions, a dry run and a single simple-English interview paragraph. For recursion, the practical optimal solution may be iterative. Completing a fixed question list is not a guarantee of mastery.

## 6. Run the examples

Run each notebook from top to bottom in VS Code. To execute all concept and practice code cells using the Python standard library, run from the repository root:

```bash
python3 01_foundations/05_recursion/verify_notebooks.py
```

The script reports the notebook and cell if execution fails. Slow baselines are for small inputs; do not disable assertions or blindly increase the recursion limit.

**[Open the full question-by-question practice checklist](questions/README.md)** · [Study standard](../../00_guide/dsa_study_format.md) · [Back to Foundations](../README.md)

Next: [Core problem-solving patterns](../../02_core_problem_solving_patterns/README.md), beginning with Sorting.
