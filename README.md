# DSA-MPython

**Data Structures & Algorithms in Python — from fundamentals to advanced coding interviews.**

A concept-first learning repository that explains how algorithms work, why they are correct, and how to derive efficient solutions independently. Each chapter combines theory, Python implementations, dry runs, complexity analysis and interview-oriented practice.

**Python 3.10+ · 5 learning phases · 24 chapters · 344 Jupyter notebooks**

## Repository at a glance

| Learning material | Coverage |
|---|---:|
| Concept and revision notebooks | 183 |
| Coding practice notebooks | 160 |
| Complexity practice notebook | 1 |
| Coding practice entries | 519 |
| Complexity exercises | 80 |
| Algorithmic patterns in the master guide | 148 |
| Python operation and algorithm complexity entries | 290 |
| Interview preparation sections | 29 |

The practice collection contains 599 entries, including variations and complexity exercises; this is not a count of unique LeetCode problems.

## Study & interview guides

All supporting references are available in [00_guide](./00_guide/).

| Guide | Purpose |
|---|---|
| [DSA Study Format](./00_guide/dsa_study_format.md) | Understand the structure of concept notebooks and practice solutions. |
| [Pattern Cheat Sheet](./00_guide/pattern_cheatsheet_guide.md) | Recognise problem signals, choose suitable algorithms and understand their conditions and common traps. |
| [Python Complexity Reference](./00_guide/Python_Complexity_Reference.md) | Review time and space costs, Python operations, algorithm bounds and version-specific behavior. |
| [Interview Preparation Guide](./00_guide/Interview_Guide_Corrected.md) | Prepare for coding, core CS, SQL, backend, system design, behavioral interviews, Cloud/DevOps, AI and ML roles. |

## Learning roadmap

### Phase 01 — [Foundations](./01_foundations/)

Build the language, data structure and complexity foundations required for later chapters.

| Chapter | Focus |
|---|---|
| [01. Time & Space Complexity](./01_foundations/01_time_and_space_complexity/) | Asymptotic analysis, loops, recurrences, memory and Python operation costs |
| [02. Arrays](./01_foundations/02_arrays/) | Traversal, mutation, running state, rearrangement and matrix patterns |
| [03. Strings](./01_foundations/03_strings/) | String operations, character frequencies, matching and transformations |
| [04. Hashing](./01_foundations/04_hashing/) | Sets, maps, counting, complements, signatures and lookup-based patterns |
| [05. Recursion](./01_foundations/05_recursion/) | Base cases, recursive state, recursion trees and divide-and-conquer reasoning |

### Phase 02 — [Core Problem-Solving Patterns](./02_core_problem_solving_patterns/)

Learn reusable techniques for reducing search space and avoiding repeated work.

| Chapter | Focus |
|---|---|
| [01. Sorting](./02_core_problem_solving_patterns/01_sorting/) | Comparison sorting, partitioning, ordering and selection |
| [02. Two Pointers](./02_core_problem_solving_patterns/02_two_pointers/) | Opposite-end scans, read/write pointers and safe candidate elimination |
| [03. Sliding Window](./02_core_problem_solving_patterns/03_sliding_window/) | Fixed and variable windows, frequency constraints and monotonic validity |
| [04. Prefix Sum & Difference Array](./02_core_problem_solving_patterns/04_prefix_sum_difference_array/) | Cumulative values, range queries, prefix matching and offline updates |
| [05. Binary Search](./02_core_problem_solving_patterns/05_binary_search/) | Exact search, boundaries, monotone predicates and binary search on answers |

### Phase 03 — [Data Structures](./03_data_structures/)

Understand structural invariants, operations, implementations and applications.

| Chapter | Focus |
|---|---|
| [01. Linked List](./03_data_structures/01_linked_list/) | Pointer manipulation, reversal, merging, intersections and cycles |
| [02. Stack & Monotonic Stack](./03_data_structures/02_stack_monotonic_stack/) | LIFO processing, expressions, nearest-element queries and monotonic boundaries |
| [03. Queue & Deque](./03_data_structures/03_queue_deque/) | FIFO processing, double-ended queues and window extrema |
| [04. Binary Tree & BST](./03_data_structures/04_binary_tree_bst/) | Traversals, recursive tree reasoning, paths and BST ordering |
| [05. Heap & Priority Queue](./03_data_structures/05_heap_priority_queue/) | Priority processing, top-k selection, streaming and merging |

### Phase 04 — [Advanced Problem-Solving Patterns](./04_advanced_problem_solving_patterns/)

Develop reasoning for search spaces, connectivity, optimization and repeated subproblems.

| Chapter | Focus |
|---|---|
| [01. Backtracking](./04_advanced_problem_solving_patterns/01_backtracking/) | Enumeration, recursive choices, state restoration and pruning |
| [02. Bit Manipulation](./04_advanced_problem_solving_patterns/02_bit_manipulation/) | Bit operations, XOR, masks and subset representations |
| [03. Trie](./04_advanced_problem_solving_patterns/03_trie/) | Prefix trees, word lookup and trie-based search |
| [04. Greedy & Intervals](./04_advanced_problem_solving_patterns/04_greedy_intervals/) | Local-choice proofs, scheduling, interval merging and overlap |
| [05. Graphs](./04_advanced_problem_solving_patterns/05_graphs/) | BFS, DFS, connectivity, topological ordering, shortest paths and spanning trees |
| [06. Dynamic Programming](./04_advanced_problem_solving_patterns/06_dynamic_programming/) | State design, transitions, knapsack, sequences, grids and advanced DP |

### Phase 05 — [Advanced Interview Preparation](./05_advanced_interview_preparation/)

Explore more specialized algorithms, mathematical reasoning and stateful design problems.

| Chapter | Focus |
|---|---|
| [01. Advanced DSA](./05_advanced_interview_preparation/01_advanced_dsa/) | Advanced data structures and combined algorithmic techniques |
| [02. Math & Number Theory](./05_advanced_interview_preparation/02_math_and_number_theory/) | Divisibility, primes, modular arithmetic and mathematical problem solving |
| [03. Design Problems](./05_advanced_interview_preparation/03_design_problems/) | Data structure design, caches and stateful operations |

## Learning material and approach

Each chapter README provides a concept study order and links to related practice. Concept notebooks explain terminology, syntax, algorithms, invariants, examples and common mistakes. Practice notebooks develop solutions from a straightforward baseline to improved methods where applicable, with executable Python implementations, dry runs, time and space analysis, and interview explanations.

| Practice category | Purpose |
|---|---|
| Must-do | Essential patterns and foundational questions |
| Strengthening | Variations that develop independent problem-solving |
| Advanced / prerequisites | More challenging problems and combinations of previously learned concepts |

Attempt unfamiliar problems independently before reading solutions. Use the pattern guide to compare possible approaches, prove the chosen invariant or recurrence, and use the complexity reference to account for Python-specific costs. Learn recursion before recursive algorithms, preview prefix sums before prefix-based hashing, and study bit manipulation before XOR tries or bitmask DP.

## Repository structure

~~~text
DSA-MPython/
├── README.md
├── 00_guide/
├── 01_foundations/
├── 02_core_problem_solving_patterns/
├── 03_data_structures/
├── 04_advanced_problem_solving_patterns/
└── 05_advanced_interview_preparation/
~~~

Most chapters contain a README, a `concepts/` directory for theory and revision, and a `questions/` directory for practice. The Time & Space Complexity chapter uses its own numbered notebook sequence.

## Working with notebooks

Use Python 3.10+ and a Jupyter-compatible environment, such as VS Code with Python and Jupyter support. Open the relevant notebook and run its cells in order. Version-specific APIs are identified where relevant.

**Historical runtime verification:** The repository records 344/344 notebooks passing at commit [5961593](https://github.com/manish9608mk/DSA-MPython/commit/5961593). Later documentation changes are not a fresh runtime test. Passing supplied assertions does not prove correctness for every possible input.

---

**Goal:** Understand the concept, derive the algorithm, justify correctness and complexity, and solve unfamiliar problems independently.
