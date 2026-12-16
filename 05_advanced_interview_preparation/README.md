# Phase 05 — Advanced Interview Preparation

Build on the preceding phases. Learn to select advanced structures by workload, derive mathematical identities, and design APIs with clear invariants and per-operation costs.

**3 chapters · 19 concept/revision notebooks · 14 practice notebooks · 43 question entries**

[Full roadmap](../README.md) | [Previous phase](../04_advanced_problem_solving_patterns/README.md) | [Study standard](../00_guide/dsa_study_format.md)

## 1. Recommended learning order

| Order | Chapter | Concepts / revision | Practice notebooks | Questions |
|---:|---|---:|---:|---:|
| 1 | [Advanced DSA](01_advanced_dsa/README.md) | 7 | 4 | 12 |
| 2 | [Math & Number Theory](02_math_and_number_theory/README.md) | 6 | 5 | 15 |
| 3 | [Design Problems](03_design_problems/README.md) | 6 | 5 | 16 |
| **Total** | | **19** | **14** | **43** |

## 2. What you will learn

| Chapter | Essential skills | Advanced applications |
|---|---|---|
| Advanced DSA | Fenwick, segment tree, static range queries, coordinate compression | Lazy propagation, SCC, bridges, Euler paths, binary lifting and LCA |
| Math & Number Theory | GCD, LCM, primality, sieve, exact integer arithmetic, modular power | Extended Euclid, combinatorics, Catalan numbers, inclusion-exclusion |
| Design Problems | API contracts, maps, histories, cache recency and streaming | LFU, TTL, snapshot histories, rate limits, Bloom filters, system design trade-offs |

## 3. Practice priorities

| Chapter | Must-do | Strengthening | Advanced / prerequisites | practice questions |
|---|---:|---:|---:|---|
| Advanced DSA | 3 | 4 | 5 | [Question-wise roadmap](01_advanced_dsa/questions/README.md) |
| Math & Number Theory | 6 | 6 | 3 | [Question-wise roadmap](02_math_and_number_theory/questions/README.md) |
| Design Problems | 7 | 5 | 4 | [Question-wise roadmap](03_design_problems/questions/README.md) |
| **Total** | **16** | **15** | **12** | **43 entries** |

Must-do builds essential skills. Strengthening strengthens transfer. Advanced / prerequisites includes advanced or prerequisite-based applications. Some questions revisit earlier patterns with a different technique; guided exercises need no external judge.

## 4. Study workflow

1. Read the beginner foundations and relevant concept notebook.
2. Draw the state, invariant and update path.
3. Derive a simple reference before choosing the optimized method.
4. State preprocessing, per-operation cost, worst-case versus amortized behavior, and auxiliary storage.
5. Run the shared assertions and add edge cases.
6. Practise explaining the solution in one natural interview paragraph.

## 5. Quick revision

| Chapter | Start here | Revision |
|---|---|---|
| Advanced DSA | [Beginner foundations](01_advanced_dsa/concepts/00_beginner_foundations.ipynb) | [Cheat sheet](01_advanced_dsa/concepts/99_detailed_revision_cheatsheet.ipynb) |
| Math & Number Theory | [Beginner foundations](02_math_and_number_theory/concepts/00_beginner_foundations.ipynb) | [Cheat sheet](02_math_and_number_theory/concepts/99_detailed_revision_cheatsheet.ipynb) |
| Design Problems | [Beginner foundations](03_design_problems/concepts/00_beginner_foundations.ipynb) | [Cheat sheet](03_design_problems/concepts/99_detailed_revision_cheatsheet.ipynb) |

## 6. Interview decision guide

| Requirement | Start with |
|---|---|
| Static range sum | Prefix sums |
| Mutable range sum | Fenwick or segment tree |
| Range updates with aggregate queries | Lazy segment tree |
| Static idempotent range query | Sparse table |
| Directed mutual reachability | SCC |
| Repeated ancestor queries | Binary lifting |
| Huge exponent | Binary exponentiation |
| Overlapping sets | Inclusion-exclusion |
| Efficient persistent in-memory API | Explicit state invariants and suitable data structures |

## 7. Verification and limitations

The dedicated question notebook structure, assertion presence, roadmap counts and phase links have been checked. All 344 notebooks passed the local runtime audit reported for commit `5961593` (zero failures). Passing the supplied assertions does not prove correctness for every possible input. Some alternative algorithms are explained rather than separately implemented. Design exercises are single-process examples, not production distributed systems.

[Return to full roadmap](../README.md)
