# Linked List in Python — DSA learning roadmap

**6 concept/revision notebooks · 5 practice notebooks · 19 question entries.**

Learn object identity, link manipulation, runner patterns, sorting and design. Prerequisites: Arrays, Recursion, Hashing and Two Pointers.

## 1. Concept study order

| Order | Notebook |
|---|---|
| 00 | [Linked List — from zero to nodes and references](concepts/00_linked_list_and_python_basics.ipynb) |
| 01 | [Insertion, deletion, dummy nodes and reversal](concepts/01_operations_dummy_and_reversal.ipynb) |
| 02 | [Fast/slow pointers and fixed gaps](concepts/02_fast_slow_and_gap_pointers.ipynb) |
| 03 | [Merge, split and rearrange linked lists](concepts/03_merge_sort_and_rearrangement.ipynb) |
| 04 | [Doubly linked lists, sentinel design and random links](concepts/04_doubly_linked_lists_and_design.ipynb) |
| 05 | [Linked List — detailed revision cheatsheet](concepts/05_detailed_revision_cheatsheet.ipynb) |

## 2. Must-do — 9 questions

- [Q01 — Reverse Linked List (LC 206)](questions/01_basic_link_operations.ipynb) — Keep prev reversed prefix and cur untouched suffix; save next before redirecting.
- [Q02 — Remove Linked List Elements (LC 203)](questions/01_basic_link_operations.ipynb) — Dummy predecessor; delete next without advancing predecessor.
- [Q03 — Remove Duplicates from Sorted List (LC 83)](questions/01_basic_link_operations.ipynb) — Compare cur with cur.next; bypass duplicate or advance cur.

- [Q05 — Middle of the Linked List (LC 876)](questions/02_runner_patterns.ipynb) — Slow one link, fast two until fast or fast.next is None.
- [Q06 — Remove Nth Node From End of List (LC 19)](questions/02_runner_patterns.ipynb) — Keep gap n between fast and slow starting from dummy; advance until fast last.
- [Q07 — Linked List Cycle (LC 141)](questions/02_runner_patterns.ipynb) — Floyd runners meet iff cycle exists.

- [Q09 — Intersection of Two Linked Lists (LC 160)](questions/03_identity_merge_and_partition.ipynb) — Walk each chain then switch to other head; equal total distance aligns cursors.
- [Q10 — Merge Two Sorted Lists (LC 21)](questions/03_identity_merge_and_partition.ipynb) — Dummy tail; append smaller head, attach remainder.

- [Q17 — Add Two Numbers (LC 2)](questions/05_reversal_arithmetic_and_duplicates.ipynb) — **Medium**. Simulate school addition from least significant digit with carry.

## 3. Strengthening — 6 questions

- [Q04 — Reverse Linked List II (LC 92)](questions/01_basic_link_operations.ipynb) — Dummy predecessor and head-insertion inside region; tail remains fixed.

- [Q08 — Linked List Cycle II (LC 142)](questions/02_runner_patterns.ipynb) — After meeting reset slow to head, advance both one step; meet at entry by modular-distance proof.

- [Q11 — Sort List (LC 148)](questions/03_identity_merge_and_partition.ipynb) — Split at middle and cut; recursively sort and relink merge.
- [Q12 — Partition List (LC 86)](questions/03_identity_merge_and_partition.ipynb) — Use dummy tails, save next, append; terminate second tail and connect.

- [Q16 — Reorder List (LC 143)](questions/05_reversal_arithmetic_and_duplicates.ipynb) — **Medium**. Find midpoint with slow/fast pointers, detach second half, reverse it, then weave one node from each half.
- [Q19 — Remove Duplicates from Sorted List II (LC 82)](questions/05_reversal_arithmetic_and_duplicates.ipynb) — **Medium**. Sorted equal values form contiguous runs.

## 4. Advanced / prerequisites — 4 questions

- [Q13 — Palindrome Linked List (LC 234)](questions/04_advanced_design_and_restoration.ipynb) — Reverse second half, compare, then reverse again and reconnect.
- [Q14 — Copy List with Random Pointer (LC 138)](questions/04_advanced_design_and_restoration.ipynb) — Two-pass map is practical and nonmutating; interleaving saves auxiliary map but must restore original.
- [Q15 — LRU Cache (LC 146)](questions/04_advanced_design_and_restoration.ipynb) — Dictionary points to doubly linked nodes; sentinel list MRU→LRU. Move on access and evict tail predecessor.

- [Q18 — Reverse Nodes in k-Group (LC 25)](questions/05_reversal_arithmetic_and_duplicates.ipynb) — **Hard**. Before mutating, find kth node after group predecessor.

## 5. Connect to previous chapters

[Arrays](../../01_foundations/02_arrays/README.md) — compare random access and memory. [Recursion](../../01_foundations/05_recursion/README.md) — stack depth. [Two Pointers](../../02_core_problem_solving_patterns/02_two_pointers/README.md) — runner and gap invariants.

## 6. Mastery checklist

Draw node references, prove reversal and runner invariants, handle dummy nodes, compare identity not value, and restore input when promised. Test empty/singleton, repeated values and head/tail modifications. Follow the [study format](../../00_guide/dsa_study_format.md).

[Full practice roadmap](questions/README.md) · [Revision](concepts/05_detailed_revision_cheatsheet.ipynb) · [Phase 03](../README.md)
