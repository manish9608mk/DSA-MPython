# Phase 02 — Core Problem-Solving Patterns

Build on the Python foundations by learning five reusable problem-solving patterns. Derive the invariant, identify what repeated work can be eliminated, prove why the optimization works, and test it independently.

**5 chapters · 44 concept/revision notebooks · 39 practice notebooks · 116 question entries**

[Full DSA roadmap](../README.md) | [Previous phase](../01_foundations/README.md) | [Study format](../00_guide/dsa_study_format.md)

## 1. Recommended learning order

| Order | Chapter | Concepts / revision | Practice notebooks | Questions |
|---:|---|---:|---:|---:|
| 01 | [Sorting](01_sorting/README.md) | 11 | 9 | 34 |
| 02 | [Two Pointers](02_two_pointers/README.md) | 11 | 8 | 24 |
| 03 | [Sliding Window](03_sliding_window/README.md) | 7 | 8 | 19 |
| 04 | [Prefix Sum & Difference Array](04_prefix_sum_difference_array/README.md) | 7 | 7 | 18 |
| 05 | [Binary Search](05_binary_search/README.md) | 8 | 7 | 21 |
| **Total** | | **44** | **39** | **116** |

Each chapter links concept notebooks to graded practice. Counts refer to question entries; an earlier question may be revisited to teach a different invariant.

## 2. What you will learn

| Chapter | Essential skills | Advanced applications / previews |
|---|---|---|
| Sorting | Elementary algorithms, stability, merge, partition, heap, bounded keys, Python sorting | Selection, inversion counting, interval proofs |
| Two Pointers | Safe elimination, stable filtering, merge, matching, fixed-element search | Greedy exchange, bulk counting, rainwater, fast/slow preview |
| Sliding Window | Rolling sums, fixed and variable windows, frequency state, shortest/longest | Exactly-K counts, minimum cover, monotonic deque, signed sums |
| Prefix Sum & Difference Array | Immutable range queries, prefix maps, signed exact sums, modular states, offline updates | XOR, sparse event sweep, 2D inclusion-exclusion and rectangle counting |
| Binary Search | Sorted search, bounds, monotone predicates, rotated search and peaks | Answer-space feasibility, rank counting, median partition, approximate search |

## 3. Practice priorities

| Chapter | Must-do | Strengthening | Advanced / prerequisites | Practice roadmap |
|---|---:|---:|---:|---|
| Sorting | 18 | 6 | 10 | [Question-wise roadmap](01_sorting/questions/README.md) |
| Two Pointers | 15 | 5 | 4 | [Question-wise roadmap](02_two_pointers/questions/README.md) |
| Sliding Window | 11 | 3 | 5 | [Question-wise roadmap](03_sliding_window/questions/README.md) |
| Prefix Sum & Difference Array | 10 | 5 | 3 | [Question-wise roadmap](04_prefix_sum_difference_array/questions/README.md) |
| Binary Search | 12 | 4 | 5 | [Question-wise roadmap](05_binary_search/questions/README.md) |
| **Total** | **66** | **23** | **27** | **116 entries** |

- **Must-do:** Study essential concepts and derive the first-pass solutions.
- **Strengthening:** Strengthen weak patterns and compare trade-offs.
- **Advanced / prerequisites:** Revisit prerequisite-based extensions after learning their supporting techniques.

## 4. Study workflow for every chapter

1. Understand the contract, Python operation costs, and real-world analogy.
2. Trace the baseline on a small example and identify repeated work.
3. Attempt the question independently before reading the solution.
4. Derive the optimized invariant and prove that discarded candidates are irrelevant.
5. Run the supplied assertions and add boundary cases or a small brute-force oracle.
6. Explain time, auxiliary space, preprocessing and output costs separately.
7. Practise the interview paragraph in your own words and revise using the cheat sheet.

Use the [five-section study standard](../00_guide/dsa_study_format.md). Slow baselines are designed for small examples, not large judge inputs. Run notebooks from top to bottom using Python 3.10+.

## 5. Quick revision links

| Chapter | Start here | Revision |
|---|---|---|
| Sorting | [Introduction](01_sorting/concepts/00_sorting_and_python_basics.ipynb) | [Cheat sheet](01_sorting/concepts/10_detailed_revision_cheatsheet.ipynb) |
| Two Pointers | [Introduction](02_two_pointers/concepts/00_two_pointers_and_python_basics.ipynb) | [Cheat sheet](02_two_pointers/concepts/10_detailed_revision_cheatsheet.ipynb) |
| Sliding Window | [Introduction](03_sliding_window/concepts/00_sliding_window_and_python_basics.ipynb) | [Cheat sheet](03_sliding_window/concepts/06_detailed_revision_cheatsheet.ipynb) |
| Prefix Sum & Difference Array | [Introduction](04_prefix_sum_difference_array/concepts/00_prefix_sum_and_python_basics.ipynb) | [Cheat sheet](04_prefix_sum_difference_array/concepts/06_detailed_revision_cheatsheet.ipynb) |
| Binary Search | [Introduction](05_binary_search/concepts/00_binary_search_and_python_basics.ipynb) | [Cheat sheet](05_binary_search/concepts/07_detailed_revision_cheatsheet.ipynb) |

## 6. Pattern selection

| Signal | Start with |
|---|---|
| Ordering simplifies matching or adjacency | Sorting |
| Two positions can safely eliminate candidates or compact a prefix | Two Pointers |
| Contiguous range with incrementally maintainable state | Sliding Window |
| Static range queries or exact signed subarray conditions | Prefix Sum / Hashing |
| Offline range increments | Difference Array |
| Monotone decision or sorted boundary | Binary Search |

No pattern applies merely because a problem contains an array. Prove the contract and account for preprocessing before choosing it.

## 7. Next phase

Continue to [Phase 03 — Data Structures](../03_data_structures/) after mastering the essential patterns. Revisit the deque, heap, linked-list and dynamic range-query applications when their prerequisites are available.

[Return to full DSA roadmap](../README.md)
