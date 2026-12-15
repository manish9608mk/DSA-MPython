# Queue & Deque — practice

[Concept roadmap](../README.md) · [Revision](../concepts/04_detailed_revision_cheatsheet.ipynb)

## Stage A — 4 must-do questions

### Queue and stack design

Read [concept 1](../concepts/01_queue_design_and_amortization.ipynb).

- [Q01 — Implement Queue using Stacks (LC 232)](01_queue_design.ipynb) — Transfer input only when output empty; output top is oldest remaining item.
- [Q02 — Implement Stack using Queues (LC 225)](01_queue_design.ipynb) — Rotate older elements on each push so newest is at front.
- [Q03 — Design Circular Queue (LC 622)](01_queue_design.ipynb) — Use modular indices and size, insertion index (h+n)%k.

### FIFO simulation and expiry

Read [concept 2](../concepts/02_fifo_simulation_and_bfs.ipynb).

- [Q04 — Number of Recent Calls (LC 933)](02_fifo_simulation.ipynb) — Append time and evict strictly older front items.

## Stage B — 1 strengthening questions

### Monotonic deque applications

Read [concept 3](../concepts/03_monotonic_deque_and_window_extrema.ipynb).

- [Q08 — Sliding Window Maximum (LC 239)](04_monotonic_deque_applications.ipynb) — Expire front indices, remove dominated back indices, append current.

## Stage C — 0 prerequisite-based applications

[Study format](../../../00_guide/dsa_study_format.md) · [Back to chapter](../README.md)
