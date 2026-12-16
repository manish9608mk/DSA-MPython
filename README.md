# DSA-MPython

**Data Structures & Algorithms in Python — from fundamentals to advanced coding interviews.**

A structured, concept-first learning repository focused on understanding algorithms, recognizing problem-solving patterns, and deriving efficient solutions independently.

**5 learning phases · 24 chapters · Python 3.10+ recommended**

**599 practice entries** (519 coding entries, 80 complexity exercises) · **344 notebooks** (183 concept/revision, 160 coding practice, 1 complexity practice).

**Runtime verification:** 344/344 notebooks passed locally at commit `5961593`, with zero failures. Subsequent documentation-only updates do not change the notebook code. Passing the supplied tests is not proof of correctness for every input.

## Start Here

| Resource | Purpose |
| --- | --- |
| [Interview Preparation Guide](./00_guide/Interview_Guide_Corrected.md) | Plan your coding interview preparation. |
| [Pattern Cheat Sheet](./00_guide/pattern_cheatsheet_guide.md) | Review common patterns and when to use them. |
| [DSA Study Format](./00_guide/dsa_study_format.md) | Understand how concepts and practice solutions are organized. |
| [Guide index](./00_guide/README.md) | All maintained guides and navigation. |
| [Practice tracker](./00_guide/PRACTICE_TRACKER.md) | Record independent practice and revision. |
| [Python complexity reference](./00_guide/Python_Complexity_Reference.md) | Operation costs and version caveats. |
| [Testing standard](./00_guide/DSA_Testing_Standard.md) | Verify examples and notebook implementations. |
| [Original Interview Guide](./00_guide/interview_guide.md) | Superseded notice and historical version. |

## Learning Roadmap

### Phase 01 — [Foundations](./01_foundations/)

Build the fundamentals of algorithm analysis and Python problem solving.

1. [Time & Space Complexity](./01_foundations/01_time_and_space_complexity/)
2. [Arrays](./01_foundations/02_arrays/)
3. [Strings](./01_foundations/03_strings/)
4. [Hashing](./01_foundations/04_hashing/)
5. [Recursion](./01_foundations/05_recursion/)

### Phase 02 — [Core Problem-Solving Patterns](./02_core_problem_solving_patterns/)

Learn reusable techniques for reducing repeated work and finding efficient solutions.

1. [Sorting](./02_core_problem_solving_patterns/01_sorting/)
2. [Two Pointers](./02_core_problem_solving_patterns/02_two_pointers/)
3. [Sliding Window](./02_core_problem_solving_patterns/03_sliding_window/)
4. [Prefix Sum & Difference Array](./02_core_problem_solving_patterns/04_prefix_sum_difference_array/)
5. [Binary Search](./02_core_problem_solving_patterns/05_binary_search/)

### Phase 03 — [Data Structures](./03_data_structures/)

Understand how data structures work, their invariants, and their operation costs.

1. [Linked List](./03_data_structures/01_linked_list/)
2. [Stack & Monotonic Stack](./03_data_structures/02_stack_monotonic_stack/)
3. [Queue & Deque](./03_data_structures/03_queue_deque/)
4. [Binary Tree & BST](./03_data_structures/04_binary_tree_bst/)
5. [Heap & Priority Queue](./03_data_structures/05_heap_priority_queue/)

### Phase 04 — [Advanced Problem-Solving Patterns](./04_advanced_problem_solving_patterns/)

Develop reasoning for search spaces, greedy choices, graph traversal, and dynamic programming.

1. [Backtracking](./04_advanced_problem_solving_patterns/01_backtracking/)
2. [Bit Manipulation](./04_advanced_problem_solving_patterns/02_bit_manipulation/)
3. [Trie](./04_advanced_problem_solving_patterns/03_trie/)
4. [Greedy & Intervals](./04_advanced_problem_solving_patterns/04_greedy_intervals/)
5. [Graphs](./04_advanced_problem_solving_patterns/05_graphs/)
6. [Dynamic Programming](./04_advanced_problem_solving_patterns/06_dynamic_programming/)

### Phase 05 — [Advanced Interview Preparation](./05_advanced_interview_preparation/)

Explore advanced data structures, mathematical reasoning, and stateful design problems.

1. [Advanced DSA](./05_advanced_interview_preparation/01_advanced_dsa/)
2. [Math & Number Theory](./05_advanced_interview_preparation/02_math_and_number_theory/)
3. [Design Problems](./05_advanced_interview_preparation/03_design_problems/)

## How to Study

Follow this approach for each chapter:

1. **Understand** — Read the concepts, diagrams, examples, and implementation details.
2. **Attempt** — Solve the practice questions independently before opening the solutions.
3. **Optimize** — Start with brute force, identify the bottleneck, and derive a better or optimal approach.
4. **Verify** — Explain correctness, dry-run examples, test edge cases, and analyze time and auxiliary space.
5. **Revise** — Review mistakes, use the revision notes, and revisit problems through mixed, timed practice.

## Practice Categories

| Category | Focus |
| --- | --- |
| Must-do | Essential patterns and foundational questions. |
| Strengthening | Variations that develop independent problem-solving skills. |
| Advanced / prerequisites | Challenging applications and combinations of concepts. |

## Repository Structure

- `concepts/` — Theory, Python examples, implementations, and revision notebooks.
- `questions/` — Pattern-wise practice questions, solution approaches, and interview explanations.
- Chapter `README.md` — Recommended study order and navigation.
- `00_guide/` — Interview preparation and study guides.

The Time & Space Complexity chapter follows its own numbered notebook sequence.

## Prerequisites

- Learn recursion before recursive sorting, backtracking, trees, and dynamic programming.
- Preview prefix sums before prefix-sum hashing, then study the full chapter in Phase 02.
- Learn bit manipulation before XOR tries and bitmask DP.
- Treat advanced DSA and number theory as selective extensions based on your interview needs.

## Goal

Build a strong DSA foundation, recognize the right pattern, justify time–space trade-offs, and solve unfamiliar coding interview problems independently.

> Focus on understanding and reasoning, not memorizing solutions. The practice collections are curated rather than exhaustive; run the supplied examples and assertions as part of your study.
