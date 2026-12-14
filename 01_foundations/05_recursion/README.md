# Recursion in Python — DSA learning roadmap

**8 concept notebooks · 7 practice notebooks · 28 selected questions · 86 numbered implementations.** Python standard library only.

This chapter follows the established Arrays, Strings and Hashing five-section format: understanding and clarifications, baseline, better approach, recommended method with dry run and complexity, all meaningful implementations in one executable cell, and a single English interview pitch. For recursion, "optimal" need not be recursive: an iterative solution may save stack space.

## 1. Concept order

| Order | Notebook | What to learn |
|---|---|---|
| 00 | [recursion and python basics](concepts/00_recursion_and_python_basics.ipynb) | Contract, base case, progress, call stack, Python behavior, tracing and basic drills. |
| 01 | [linear recursion and state](concepts/01_linear_recursion_and_state.ipynb) | Number recursion, parameters, accumulators, indices, two pointers and slicing costs. |
| 02 | [call stack unwinding and nested data](concepts/02_call_stack_unwinding_and_nested_data.ipynb) | Pending work, stack operations, structural DFS, explicit iterator stack, mutual recursion and trampolines. |
| 03 | [recursion trees and complexity](concepts/03_recursion_trees_and_complexity.ipynb) | Call tree versus live depth, recurrence relations, Master theorem and output-sensitive bounds. |
| 04 | [halving and divide and conquer](concepts/04_halving_and_divide_and_conquer.ipynb) | Binary search, exponentiation, merge sort, segment summaries and Karatsuba preview. |
| 05 | [memoization and dynamic programming bridge](concepts/05_memoization_and_dynamic_programming_bridge.ipynb) | Overlapping states, cache keys, Fibonacci, climbing stairs and interval states. |
| 06 | [branching recursion and backtracking bridge](concepts/06_branching_recursion_and_backtracking_bridge.ipynb) | Take/skip, permutations, path copying, pruning, binary strings and Hanoi. |
| 07 | [detailed revision cheatsheet](concepts/07_detailed_revision_cheatsheet.ipynb) | Five-step framework, decision table, reusable templates and Python pitfalls. |

Read 00–04 in order, then 05–06 and revise 07. Memoization and backtracking here are introductory; full advanced chapters remain separate.

## 2. Must-do questions — 19

| Pattern | Questions |
|---|---|
| Number recursion | [Q01 — Factorial](questions/01_number_recursion.ipynb); [Q02 — Sum of digits](questions/01_number_recursion.ipynb); [Q03 — Count zero digits](questions/01_number_recursion.ipynb); [Q04 — Greatest Common Divisor](questions/01_number_recursion.ipynb) |
| Linear array/string recursion | [Q05 — Sum of an array](questions/02_linear_array_and_string_recursion.ipynb); [Q06 — Check sorted array](questions/02_linear_array_and_string_recursion.ipynb); [Q07 — First and last occurrence](questions/02_linear_array_and_string_recursion.ipynb); [Q08 — Exact palindrome check](questions/02_linear_array_and_string_recursion.ipynb); [Q09 — Reverse character list in place \(LC 344\)](questions/03_unwinding_and_nested_structures.ipynb) |
| Nested structures | [Q11 — Nested list sum](questions/03_unwinding_and_nested_structures.ipynb); [Q12 — Flatten nested list](questions/03_unwinding_and_nested_structures.ipynb) |
| Halving | [Q13 — Binary Search \(LC 704\)](questions/04_halving_and_search.ipynb); [Q14 — Pow\(x,n\) \(LC 50\)](questions/04_halving_and_search.ipynb) |
| Memoization and branching | [Q19 — Fibonacci Number \(LC 509\)](questions/05_divide_and_conquer_and_memoization.ipynb); [Q20 — Climbing Stairs \(LC 70 — DP preview\)](questions/05_divide_and_conquer_and_memoization.ipynb); [Q21 — Generate binary strings](questions/06_branching_and_generation.ipynb); [Q22 — Subsets \(LC 78\)](questions/06_branching_and_generation.ipynb); [Q23 — Permutations \(LC 46\)](questions/06_branching_and_generation.ipynb); [Q24 — Tower of Hanoi](questions/06_branching_and_generation.ipynb) |

## 3. Strengthening — 5

- [Q10 — Reverse a stack using recursion](questions/03_unwinding_and_nested_structures.ipynb) — Separate restricted stack operations from indexing.
- [Q15 — Power of Two \(LC 231\)](questions/04_halving_and_search.ipynb) — Compare recursion with bitwise invariants.
- [Q16 — Merge Sort \(LC 912 — sorting preview\)](questions/04_halving_and_search.ipynb) — Split and merge sorted halves.
- [Q17 — Maximum Subarray \(LC 53 — divide-and-conquer revision\)](questions/05_divide_and_conquer_and_memoization.ipynb) — Combine segment summaries.
- [Q18 — Majority Element \(LC 169 — divide-and-conquer revision\)](questions/05_divide_and_conquer_and_memoization.ipynb) — Find and verify half candidates.

## 4. Later applications — 4

| Prerequisite | Questions |
|---|---|
| Backtracking | [Q25 — Generate Parentheses \(LC 22\)](questions/07_cross_topic_recursion.ipynb); [Q26 — Combination Sum \(LC 39\)](questions/07_cross_topic_recursion.ipynb) |
| Binary trees | [Q27 — Maximum Depth of Binary Tree \(LC 104\)](questions/07_cross_topic_recursion.ipynb) |
| Interval recursion / DP | [Q28 — Different Ways to Add Parentheses \(LC 241\)](questions/07_cross_topic_recursion.ipynb) |

## 5. How to master recursion independently

Draw the call stack for factorial and the call tree for Fibonacci. Predict returned values before running examples. Write the smaller-problem contract before coding. For branching, draw every choice for a tiny input, then explain why no output is missing or duplicated. For memoization, count distinct states rather than calls. Compare recursion with iteration and explain which is preferable in Python. Solve the 24 foundation and strengthening questions, then attempt 10–15 unseen problems using the same patterns. Review any failed cases.

## 6. Execute every notebook

From the repository root, run this standard-library-only check with assertions enabled:

```bash
python3 - <<'PY'
import json
from pathlib import Path
root = Path("01_foundations/05_recursion")
for path in sorted(root.rglob("*.ipynb")):
    namespace = {"__name__": "__main__"}
    for i, cell in enumerate(json.loads(path.read_text(encoding="utf-8"))["cells"], 1):
        if cell["cell_type"] == "code":
            exec(compile("".join(cell["source"]), f"{path}:cell{i}", "exec"), namespace)
    print("PASS:", path)
PY
```

This stops on the first failing cell and reports its location. Do not run exponential baselines on large inputs or blindly increase the recursion limit. Arithmetic operation counts are not exact big-integer bit costs.

[Full practice checklist](questions/README.md) · [Study standard](../../00_guide/dsa_study_format.md) · [Foundations](../README.md)

Next: Core problem-solving patterns, beginning with Sorting.
