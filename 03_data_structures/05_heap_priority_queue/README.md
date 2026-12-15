# Heap & Priority Queue in Python — DSA learning roadmap

**6 concept/revision notebooks · 4 practice notebooks · 16 question entries.**

Study the heap invariant, array representation, sift operations, heapify, selection, merging, median and scheduling. Prerequisites: Arrays, Sorting, Hashing, Queue and Binary Tree.

## 1. Concept study order

| Order | Notebook |
|---|---|
| 0 | [Heap and Priority Queue — fundamentals](concepts/00_heap_and_python_basics.ipynb) |
| 1 | [Sift up/down, heapify and heap sort](concepts/01_sift_operations_heapify_and_sort.ipynb) |
| 2 | [Top-K selection and streaming statistics](concepts/02_top_k_and_streaming.ipynb) |
| 3 | [K-way merge and greedy priority processing](concepts/03_k_way_merge_and_greedy.ipynb) |
| 4 | [Two heaps, median and lazy deletion](concepts/04_two_heaps_and_lazy_deletion.ipynb) |
| 5 | [Heap & Priority Queue — detailed revision](concepts/05_detailed_revision_cheatsheet.ipynb) |

## 2. Must-do — 5 questions

- [Q01 — Kth Largest Element in an Array (LC 215)](questions/01_top_k_selection.ipynb) — **Medium**. Retain k largest elements in min-heap; root is kth largest.
- [Q02 — Kth Largest Element in a Stream (LC 703)](questions/01_top_k_selection.ipynb) — **Easy**. Bounded min-heap of k largest.
- [Q03 — Top K Frequent Elements (LC 347)](questions/01_top_k_selection.ipynb) — **Medium**. Maintain bounded heap keyed by frequency; integer value breaks ties.

- [Q05 — Last Stone Weight (LC 1046)](questions/02_merge_and_priority_simulation.ipynb) — **Easy**. Negate keys, pop twice, push positive difference as negative.
- [Q08 — Kth Smallest Element in a Sorted Matrix (LC 378)](questions/02_merge_and_priority_simulation.ipynb) — **Medium**. Merge sorted rows with min-heap; stop at kth pop.

## 3. Strengthening — 5 questions

- [Q04 — K Closest Points to Origin (LC 973)](questions/01_top_k_selection.ipynb) — **Medium**. Keep k closest points using negated distance in a min-heap; root represents farthest retained.

- [Q06 — Merge k Sorted Lists (LC 23)](questions/02_merge_and_priority_simulation.ipynb) — **Hard**. Heap contains one unread node per nonempty source; tie-break with unique counter.
- [Q07 — Minimum Cost to Connect Sticks (LC 1167)](questions/02_merge_and_priority_simulation.ipynb) — **Medium**. Min-heap pops two smallest and reinserts combined length.

- [Q11 — Task Scheduler (LC 621)](questions/03_two_heaps_and_advanced.ipynb) — **Medium**. For length N, maximum frequency f and c labels tied at f, answer max(N,(f-1)*(n+1)+c). The repeated most frequent labels impose f-1 blocks, with c final tasks; other tasks fill gaps.

- [Q15 — Reorganize String (LC 767)](questions/04_advanced_heap_applications.ipynb) — **Medium**. Max heap of counts: pop largest remaining character, hold previous character out for one step, then reinsert it if copies remain.

## 4. Advanced / prerequisites — 6 questions

- [Q09 — Find Median from Data Stream (LC 295)](questions/03_two_heaps_and_advanced.ipynb) — **Hard**. Balance lower max-heap and upper min-heap; roots give median.
- [Q10 — Find K Pairs with Smallest Sums (LC 373)](questions/03_two_heaps_and_advanced.ipynb) — **Medium**. Each fixed a[i] defines sorted stream of sums with b[j]. Start first min(k,m) rows and merge heads; ties may be returned in any order.
- [Q12 — Single-Threaded CPU (LC 1834)](questions/03_two_heaps_and_advanced.ipynb) — **Medium**. Advance time to next arrival if idle, enqueue all arrived tasks, pop (duration,index).

- [Q13 — Sliding Window Median (LC 480)](questions/04_advanced_heap_applications.ipynb) — **Hard**. Maintain sorted list with bisect insertion/deletion: O(nk) time due to shifts, O(k) extra..
- [Q14 — IPO (LC 502)](questions/04_advanced_heap_applications.ipynb) — **Hard**. At each step scan unused feasible projects for largest profit.
- [Q16 — Trapping Rain Water II (LC 407)](questions/04_advanced_heap_applications.ipynb) — **Hard**. Compute minimax escape level for every cell via multi-source Dijkstra from boundary.

## 5. Mastery checklist

Explain heap order versus sorted order, sift direction, linear heapify, bounded heaps, k-way merge, median balance, tie breaking and lazy deletion. Connect to [Sorting](../../02_core_problem_solving_patterns/01_sorting/README.md), [Binary Tree](../04_binary_tree_bst/README.md) and [Queue](../03_queue_deque/README.md).

[Practice roadmap](questions/README.md) · [Revision](concepts/05_detailed_revision_cheatsheet.ipynb) · [Phase 03](../README.md)
