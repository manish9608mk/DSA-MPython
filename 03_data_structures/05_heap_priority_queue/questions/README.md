# Heap & Priority Queue — practice

[Concept roadmap](../README.md) · [Revision](../concepts/05_detailed_revision_cheatsheet.ipynb)

## Stage A — 5 must-do questions

### Top-k selection and bounded heaps

Read [concept 2](../concepts/02_top_k_and_streaming.ipynb).

- [Q01 — Kth Largest Element in an Array (LC 215)](01_top_k_selection.ipynb) — **Medium**. Retain k largest elements in min-heap; root is kth largest.
- [Q02 — Kth Largest Element in a Stream (LC 703)](01_top_k_selection.ipynb) — **Easy**. Bounded min-heap of k largest.
- [Q03 — Top K Frequent Elements (LC 347)](01_top_k_selection.ipynb) — **Medium**. Maintain bounded heap keyed by frequency; integer value breaks ties.

### Merge and priority simulation

Read [concept 3](../concepts/03_k_way_merge_and_greedy.ipynb).

- [Q05 — Last Stone Weight (LC 1046)](02_merge_and_priority_simulation.ipynb) — **Easy**. Negate keys, pop twice, push positive difference as negative.
- [Q08 — Kth Smallest Element in a Sorted Matrix (LC 378)](02_merge_and_priority_simulation.ipynb) — **Medium**. Merge sorted rows with min-heap; stop at kth pop.

## Stage B — 5 strengthening questions

### Top-k selection and bounded heaps

Read [concept 2](../concepts/02_top_k_and_streaming.ipynb).

- [Q04 — K Closest Points to Origin (LC 973)](01_top_k_selection.ipynb) — **Medium**. Keep k closest points using negated distance in a min-heap; root represents farthest retained.

### Merge and priority simulation

Read [concept 3](../concepts/03_k_way_merge_and_greedy.ipynb).

- [Q06 — Merge k Sorted Lists (LC 23)](02_merge_and_priority_simulation.ipynb) — **Hard**. Heap contains one unread node per nonempty source; tie-break with unique counter.
- [Q07 — Minimum Cost to Connect Sticks (LC 1167)](02_merge_and_priority_simulation.ipynb) — **Medium**. Min-heap pops two smallest and reinserts combined length.

### Two heaps and advanced candidate search

Read [concept 4](../concepts/04_two_heaps_and_lazy_deletion.ipynb).

- [Q11 — Task Scheduler (LC 621)](03_two_heaps_and_advanced.ipynb) — **Medium**. For length N, maximum frequency f and c labels tied at f, answer max(N,(f-1)*(n+1)+c). The repeated most frequent labels impose f-1 blocks, with c final tasks; other tasks fill gaps.

### Additional practice

- [Q15 — Reorganize String (LC 767)](04_advanced_heap_applications.ipynb) — **Medium**. Max heap of counts: pop largest remaining character, hold previous character out for one step, then reinsert it if copies remain. [Concept](../concepts/04_two_heaps_and_lazy_deletion.ipynb).

## Stage C — 6 prerequisite-based applications

### Two heaps and advanced candidate search

Read [concept 4](../concepts/04_two_heaps_and_lazy_deletion.ipynb).

- [Q09 — Find Median from Data Stream (LC 295)](03_two_heaps_and_advanced.ipynb) — **Hard**. Balance lower max-heap and upper min-heap; roots give median.
- [Q10 — Find K Pairs with Smallest Sums (LC 373)](03_two_heaps_and_advanced.ipynb) — **Medium**. Each fixed a[i] defines sorted stream of sums with b[j]. Start first min(k,m) rows and merge heads; ties may be returned in any order.
- [Q12 — Single-Threaded CPU (LC 1834)](03_two_heaps_and_advanced.ipynb) — **Medium**. Advance time to next arrival if idle, enqueue all arrived tasks, pop (duration,index).

### Additional practice

- [Q13 — Sliding Window Median (LC 480)](04_advanced_heap_applications.ipynb) — **Hard**. Maintain sorted list with bisect insertion/deletion: O(nk) time due to shifts, O(k) extra.. [Concept](../concepts/04_two_heaps_and_lazy_deletion.ipynb).
- [Q14 — IPO (LC 502)](04_advanced_heap_applications.ipynb) — **Hard**. At each step scan unused feasible projects for largest profit. [Concept](../concepts/04_two_heaps_and_lazy_deletion.ipynb).
- [Q16 — Trapping Rain Water II (LC 407)](04_advanced_heap_applications.ipynb) — **Hard**. Compute minimax escape level for every cell via multi-source Dijkstra from boundary. [Concept](../concepts/04_two_heaps_and_lazy_deletion.ipynb).

[Study format](../../../00_guide/dsa_study_format.md) · [Back to chapter](../README.md)
