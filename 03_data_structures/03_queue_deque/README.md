# Queue & Deque in Python — DSA learning roadmap

**5 concept/revision notebooks · 5 practice notebooks · 12 question entries.**

Learn FIFO, circular indexing, amortization, BFS frontiers and monotonic deque dominance. Prerequisites: Arrays, Stack, Two Pointers and Sliding Window.

## 1. Concept study order

| Order | Notebook |
|---|---|
| 0 | [Queue and deque — FIFO and double-ended access](concepts/00_queue_deque_and_python_basics.ipynb) |
| 1 | [Queue implementation and amortized analysis](concepts/01_queue_design_and_amortization.ipynb) |
| 2 | [FIFO simulation, event windows and breadth-first search](concepts/02_fifo_simulation_and_bfs.ipynb) |
| 3 | [Monotonic deque — candidate dominance and FIFO expiry](concepts/03_monotonic_deque_and_window_extrema.ipynb) |
| 4 | [Queue & Deque — detailed revision](concepts/04_detailed_revision_cheatsheet.ipynb) |

## 2. Must-do — 6 questions

- [Q01 — Implement Queue using Stacks (LC 232)](questions/01_queue_design.ipynb) — Transfer input only when output empty; output top is oldest remaining item.
- [Q02 — Implement Stack using Queues (LC 225)](questions/01_queue_design.ipynb) — Rotate older elements on each push so newest is at front.
- [Q03 — Design Circular Queue (LC 622)](questions/01_queue_design.ipynb) — Use modular indices and size, insertion index (h+n)%k.
- [Q04 — Number of Recent Calls (LC 933)](questions/02_fifo_simulation.ipynb) — Append time and evict strictly older front items.
- [Q05 — Time Needed to Buy Tickets (LC 2073)](questions/02_fifo_simulation.ipynb) — Persons i<=k contribute min(tickets[i],tickets[k]); later persons min(tickets[i],tickets[k]-1).
- [Q06 — Rotting Oranges (LC 994)](questions/03_bfs_frontiers.ipynb) — Multi-source BFS; enqueue all initial rotten cells, mark fresh when enqueued, track elapsed time.

## 3. Strengthening — 4 questions

- [Q07 — 01 Matrix (LC 542)](questions/03_bfs_frontiers.ipynb) — Multi-source BFS from all zeros assigns nearest distances by first discovery.
- [Q08 — Sliding Window Maximum (LC 239)](questions/04_monotonic_deque_applications.ipynb) — Expire front indices, remove dominated back indices, append current.

- [Q11 — Design Circular Deque (LC 641)](questions/05_circular_deque_and_turn_simulation.ipynb) — **Medium**. Fixed ring array: head is index of first element and size tracks occupied slots.
- [Q12 — Dota2 Senate (LC 649)](questions/05_circular_deque_and_turn_simulation.ipynb) — **Medium**. Two queues hold indices of active senators by party.

## 4. Advanced / prerequisites — 2 questions

- [Q09 — Longest Continuous Subarray With Absolute Diff Less Than or Equal to Limit (LC 1438)](questions/04_monotonic_deque_applications.ipynb) — Maintain min and max deques; shrink while range too wide.
- [Q10 — Jump Game VI (LC 1696)](questions/04_monotonic_deque_applications.ipynb) — dp[i]=a[i]+max(dp[j]) for live predecessors. Maintain decreasing deque of DP scores, expire before computing next state.

## 5. Mastery checklist

Explain FIFO, wraparound, amortization, enqueue-time marking, expiry and candidate dominance. Distinguish deque from priority queue. Revisit DP-dependent questions after dynamic programming. Connect to [Sliding Window](../../02_core_problem_solving_patterns/03_sliding_window/README.md).

[Practice roadmap](questions/README.md) · [Revision](concepts/04_detailed_revision_cheatsheet.ipynb) · [Phase 03](../README.md)
