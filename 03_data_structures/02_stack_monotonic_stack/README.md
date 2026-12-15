# Stack & Monotonic Stack in Python — DSA learning roadmap

**6 concept/revision notebooks · 5 practice notebooks · 18 question entries.**

Learn LIFO, nested state, unresolved candidates, aggregate complexity, boundary counting and stack design.

## 1. Concept study order

| Order | Notebook |
|---|---|
| 0 | [Stacks — LIFO, operations and Python memory](concepts/00_stack_and_python_basics.ipynb) |
| 1 | [Matching, cancellation and expression evaluation](concepts/01_matching_and_expression_stacks.ipynb) |
| 2 | [Monotonic stacks — unresolved candidates](concepts/02_monotonic_stack_and_next_greater.ipynb) |
| 3 | [Histogram boundaries, contribution counting and greedy stacks](concepts/03_histogram_contributions_and_boundaries.ipynb) |
| 4 | [Stack design and state simulation](concepts/04_stack_design_and_simulation.ipynb) |
| 5 | [Stack & Monotonic Stack — detailed revision](concepts/05_detailed_revision_cheatsheet.ipynb) |

## 2. Must-do — 7 questions

- [Q01 — Valid Parentheses (LC 20)](questions/01_matching_and_expression.ipynb) — **Easy**. Stack of unmatched openings; closing must match top.
- [Q02 — Remove All Adjacent Duplicates in String (LC 1047)](questions/01_matching_and_expression.ipynb) — **Easy**. Maintain fully reduced processed prefix on stack.
- [Q03 — Evaluate Reverse Polish Notation (LC 150)](questions/01_matching_and_expression.ipynb) — **Medium**. Push operands, pop right then left on operator, push result.
- [Q04 — Simplify Path (LC 71)](questions/01_matching_and_expression.ipynb) — **Medium**. Stack of canonical path components; '..' pops if possible.

- [Q05 — Daily Temperatures (LC 739)](questions/02_next_greater_and_span.ipynb) — **Medium**. Pop smaller temperatures on incoming warmer day and record index gap.
- [Q06 — Next Greater Element I (LC 496)](questions/02_next_greater_and_span.ipynb) — **Easy**. Pop unresolved smaller values, record their answer in map; query map.

- [Q12 — Min Stack (LC 155)](questions/04_design_and_simulation.ipynb) — **Medium**. Store minimum-so-far with each element.

## 3. Strengthening — 4 questions

- [Q07 — Next Greater Element II (LC 503)](questions/02_next_greater_and_span.ipynb) — **Medium**. Scan 2n positions; push indices only first pass.
- [Q08 — Online Stock Span (LC 901)](questions/02_next_greater_and_span.ipynb) — **Medium**. Pop price/span pairs <=new price; accumulate their spans.

- [Q13 — Asteroid Collision (LC 735)](questions/04_design_and_simulation.ipynb) — **Medium**. Resolve incoming negative against positive top until no collision possible.

- [Q15 — Car Fleet (LC 853)](questions/05_stack_boundaries_and_expression_extensions.ipynb) — **Medium**. Scan nearest target first, maintain time of last fleet.

## 4. Advanced / prerequisites — 7 questions

- [Q09 — Largest Rectangle in Histogram (LC 84)](questions/03_boundaries_and_greedy.ipynb) — **Hard**. Pop when shorter bar fixes right boundary, calculate full width.
- [Q10 — Sum of Subarray Minimums (LC 907)](questions/03_boundaries_and_greedy.ipynb) — **Medium**. Pop on >= to assign ties to rightmost equal minimum; multiply left/right choices.
- [Q11 — Remove K Digits (LC 402)](questions/03_boundaries_and_greedy.ipynb) — **Medium**. While budget and top>incoming, pop; remove remaining budget from tail.

- [Q14 — Decode String (LC 394)](questions/04_design_and_simulation.ipynb) — **Medium**. Push outer prefix and count at '['; on ']' repeat inner text and concatenate.

- [Q16 — Basic Calculator (LC 224)](questions/05_stack_boundaries_and_expression_extensions.ipynb) — **Hard**. Iterative stack stores previous subtotal and sign when entering parenthesis.
- [Q17 — Maximal Rectangle (LC 85)](questions/05_stack_boundaries_and_expression_extensions.ipynb) — **Hard**. For each bottom row maintain heights of consecutive ones.
- [Q18 — Sum of Subarray Ranges (LC 2104)](questions/05_stack_boundaries_and_expression_extensions.ipynb) — **Medium**. For each left endpoint extend right and update running min/max; O(n²) time O(1) extra..

## 5. Mastery checklist

Distinguish ordinary and monotonic stacks. Explain amortized pops, equality handling, contribution ownership, expression operand order and output-sensitive expansion. Test increasing, decreasing, repeated and empty inputs. Connect to [Recursion](../../01_foundations/05_recursion/README.md) and [Two Pointers](../../02_core_problem_solving_patterns/02_two_pointers/README.md).

[Practice roadmap](questions/README.md) · [Revision](concepts/05_detailed_revision_cheatsheet.ipynb) · [Phase 03](../README.md)
