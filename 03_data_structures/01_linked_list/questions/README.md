# Linked List — practice

[Concept roadmap](../README.md) · [Revision](../concepts/05_detailed_revision_cheatsheet.ipynb)

Trace references before coding. Run the tests and distinguish node identity from value equality.

## Stage A — 9 must-do questions

### Basic link operations

Read [concept 01](../concepts/01_operations_dummy_and_reversal.ipynb) first.

- [Q01 — Reverse Linked List (LC 206)](01_basic_link_operations.ipynb) — Keep prev reversed prefix and cur untouched suffix; save next before redirecting.
- [Q02 — Remove Linked List Elements (LC 203)](01_basic_link_operations.ipynb) — Dummy predecessor; delete next without advancing predecessor.
- [Q03 — Remove Duplicates from Sorted List (LC 83)](01_basic_link_operations.ipynb) — Compare cur with cur.next; bypass duplicate or advance cur.

### Runner and gap patterns

Read [concept 02](../concepts/02_fast_slow_and_gap_pointers.ipynb) first.

- [Q05 — Middle of the Linked List (LC 876)](02_runner_patterns.ipynb) — Slow one link, fast two until fast or fast.next is None.
- [Q06 — Remove Nth Node From End of List (LC 19)](02_runner_patterns.ipynb) — Keep gap n between fast and slow starting from dummy; advance until fast last.
- [Q07 — Linked List Cycle (LC 141)](02_runner_patterns.ipynb) — Floyd runners meet iff cycle exists.

### Identity, merge and partition

Read [concept 03](../concepts/03_merge_sort_and_rearrangement.ipynb) first.

- [Q09 — Intersection of Two Linked Lists (LC 160)](03_identity_merge_and_partition.ipynb) — Walk each chain then switch to other head; equal total distance aligns cursors.
- [Q10 — Merge Two Sorted Lists (LC 21)](03_identity_merge_and_partition.ipynb) — Dummy tail; append smaller head, attach remainder.

### Additional practice

- [Q17 — Add Two Numbers (LC 2)](05_reversal_arithmetic_and_duplicates.ipynb) — **Medium**. Simulate school addition from least significant digit with carry. [Concept](../concepts/01_operations_dummy_and_reversal.ipynb).

## Stage B — 6 strengthening questions

### Basic link operations

Read [concept 01](../concepts/01_operations_dummy_and_reversal.ipynb) first.

- [Q04 — Reverse Linked List II (LC 92)](01_basic_link_operations.ipynb) — Dummy predecessor and head-insertion inside region; tail remains fixed.

### Runner and gap patterns

Read [concept 02](../concepts/02_fast_slow_and_gap_pointers.ipynb) first.

- [Q08 — Linked List Cycle II (LC 142)](02_runner_patterns.ipynb) — After meeting reset slow to head, advance both one step; meet at entry by modular-distance proof.

### Identity, merge and partition

Read [concept 03](../concepts/03_merge_sort_and_rearrangement.ipynb) first.

- [Q11 — Sort List (LC 148)](03_identity_merge_and_partition.ipynb) — Split at middle and cut; recursively sort and relink merge.
- [Q12 — Partition List (LC 86)](03_identity_merge_and_partition.ipynb) — Use dummy tails, save next, append; terminate second tail and connect.

### Additional practice

- [Q16 — Reorder List (LC 143)](05_reversal_arithmetic_and_duplicates.ipynb) — **Medium**. Find midpoint with slow/fast pointers, detach second half, reverse it, then weave one node from each half. [Concept](../concepts/01_operations_dummy_and_reversal.ipynb).
- [Q19 — Remove Duplicates from Sorted List II (LC 82)](05_reversal_arithmetic_and_duplicates.ipynb) — **Medium**. Sorted equal values form contiguous runs. [Concept](../concepts/01_operations_dummy_and_reversal.ipynb).

## Stage C — 4 prerequisite-based applications

### Advanced design and restoration

Read [concept 04](../concepts/04_doubly_linked_lists_and_design.ipynb) first.

- [Q13 — Palindrome Linked List (LC 234)](04_advanced_design_and_restoration.ipynb) — Reverse second half, compare, then reverse again and reconnect.
- [Q14 — Copy List with Random Pointer (LC 138)](04_advanced_design_and_restoration.ipynb) — Two-pass map is practical and nonmutating; interleaving saves auxiliary map but must restore original.
- [Q15 — LRU Cache (LC 146)](04_advanced_design_and_restoration.ipynb) — Dictionary points to doubly linked nodes; sentinel list MRU→LRU. Move on access and evict tail predecessor.

### Additional practice

- [Q18 — Reverse Nodes in k-Group (LC 25)](05_reversal_arithmetic_and_duplicates.ipynb) — **Hard**. Before mutating, find kth node after group predecessor. [Concept](../concepts/01_operations_dummy_and_reversal.ipynb).

[Study format](../../../00_guide/dsa_study_format.md) · [Back to chapter](../README.md)
