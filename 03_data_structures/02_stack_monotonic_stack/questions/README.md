# Stack & Monotonic Stack — practice

[Concept roadmap](../README.md) · [Revision](../concepts/05_detailed_revision_cheatsheet.ipynb)

## Stage A — 7 must-do questions

### Matching and expression stacks

Read [concept 1](../concepts/01_matching_and_expression_stacks.ipynb).

- [Q01 — Valid Parentheses (LC 20)](01_matching_and_expression.ipynb) — **Easy**. Stack of unmatched openings; closing must match top.
- [Q02 — Remove All Adjacent Duplicates in String (LC 1047)](01_matching_and_expression.ipynb) — **Easy**. Maintain fully reduced processed prefix on stack.
- [Q03 — Evaluate Reverse Polish Notation (LC 150)](01_matching_and_expression.ipynb) — **Medium**. Push operands, pop right then left on operator, push result.
- [Q04 — Simplify Path (LC 71)](01_matching_and_expression.ipynb) — **Medium**. Stack of canonical path components; '..' pops if possible.

### Next greater and span

Read [concept 2](../concepts/02_monotonic_stack_and_next_greater.ipynb).

- [Q05 — Daily Temperatures (LC 739)](02_next_greater_and_span.ipynb) — **Medium**. Pop smaller temperatures on incoming warmer day and record index gap.
- [Q06 — Next Greater Element I (LC 496)](02_next_greater_and_span.ipynb) — **Easy**. Pop unresolved smaller values, record their answer in map; query map.

### Design and simulation

Read [concept 4](../concepts/04_stack_design_and_simulation.ipynb).

- [Q12 — Min Stack (LC 155)](04_design_and_simulation.ipynb) — **Medium**. Store minimum-so-far with each element.

## Stage B — 3 strengthening questions

### Next greater and span

Read [concept 2](../concepts/02_monotonic_stack_and_next_greater.ipynb).

- [Q07 — Next Greater Element II (LC 503)](02_next_greater_and_span.ipynb) — **Medium**. Scan 2n positions; push indices only first pass.
- [Q08 — Online Stock Span (LC 901)](02_next_greater_and_span.ipynb) — **Medium**. Pop price/span pairs <=new price; accumulate their spans.

### Design and simulation

Read [concept 4](../concepts/04_stack_design_and_simulation.ipynb).

- [Q13 — Asteroid Collision (LC 735)](04_design_and_simulation.ipynb) — **Medium**. Resolve incoming negative against positive top until no collision possible.

## Stage C — 4 prerequisite-based applications

### Boundary and greedy applications

Read [concept 3](../concepts/03_histogram_contributions_and_boundaries.ipynb).

- [Q09 — Largest Rectangle in Histogram (LC 84)](03_boundaries_and_greedy.ipynb) — **Hard**. Pop when shorter bar fixes right boundary, calculate full width.
- [Q10 — Sum of Subarray Minimums (LC 907)](03_boundaries_and_greedy.ipynb) — **Medium**. Pop on >= to assign ties to rightmost equal minimum; multiply left/right choices.
- [Q11 — Remove K Digits (LC 402)](03_boundaries_and_greedy.ipynb) — **Medium**. While budget and top>incoming, pop; remove remaining budget from tail.

### Design and simulation

Read [concept 4](../concepts/04_stack_design_and_simulation.ipynb).

- [Q14 — Decode String (LC 394)](04_design_and_simulation.ipynb) — **Medium**. Push outer prefix and count at '['; on ']' repeat inner text and concatenate.

[Study format](../../../00_guide/dsa_study_format.md) · [Back to chapter](../README.md)
