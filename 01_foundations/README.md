# Phase 01 — Foundations

Build the foundations of data structures and algorithms in Python before moving to specialized problem-solving patterns. Learn to derive a solution, prove why it works, implement it independently, and analyze its cost.

**5 chapters · 41 concept/revision notebooks · 43 practice notebooks · 238 question entries**

[Full DSA roadmap](../README.md) | [Study format](../00_guide/dsa_study_format.md) | [Next phase](../02_core_problem_solving_patterns/README.md)

## 1. Recommended learning order

| Order | Chapter | Concepts / revision | Practice notebooks | Questions |
|---:|---|---:|---:|---:|
| 01 | [Time & Space Complexity](01_time_and_space_complexity/00_intro.ipynb) | 8 | 1 | 80 |
| 02 | [Arrays](02_arrays/README.md) | 7 | 16 | 56 |
| 03 | [Strings](03_strings/README.md) | 9 | 10 | 38 |
| 04 | [Hashing](04_hashing/README.md) | 9 | 9 | 36 |
| 05 | [Recursion](05_recursion/README.md) | 8 | 7 | 28 |
| **Total** | | **41** | **43** | **238** |

Start with complexity analysis and then work through the chapters in order. Each chapter's roadmap explains which concepts to read before its practice groups. Some problems appear in more than one chapter to teach different patterns; the counts are question entries, not distinct online-judge problems.

## 2. What you will learn

| Chapter | Essential skills | Advanced previews |
|---|---|---|
| Complexity | Big-O, Theta, Omega, loop analysis, peak auxiliary space, Python operation costs, recurrence relations, amortized analysis | Master theorem, output-sensitive bounds, benchmarking, TLE/MLE |
| Arrays | List operations and memory, scanning, running state, two pointers, compaction, subarrays, prefix/suffix, index placement, matrix traversal | Kadane variants, majority voting, next permutation, difference arrays, 2D prefix sums |
| Strings | Immutability, construction, frequency counts, subsequences, two pointers, windows, palindrome expansion, parsing | KMP, Z algorithm, Manacher, rolling hash, Unicode and regex |
| Hashing | Dictionary and set, direct addressing, frequencies, complements, canonical keys, prefix maps, collision handling | Prefix XOR, exactly-k windows, probing, rehashing, rolling hash |
| Recursion | Contracts, base cases, progress, call stack, return flow, induction, recursion trees, divide and conquer | Memoization, subsets, permutations, combinations, backtracking and DP previews |

Advanced previews build intuition for later chapters; do not treat them as requirements to master the entire advanced syllabus now.

## 3. Practice priorities

| Chapter | First pass | Strengthening | Later applications | Practice roadmap |
|---|---:|---:|---:|---|
| Complexity | 80* | — | — | [80 analysis exercises](01_time_and_space_complexity/07_practice_questions_with_solutions.ipynb) |
| Arrays | 27 | 8 | 21 | [Question-wise roadmap](02_arrays/questions/README.md) |
| Strings | 23 | 9 | 6 | [Question-wise roadmap](03_strings/questions/README.md) |
| Hashing | 22 | 7 | 7 | [Question-wise roadmap](04_hashing/questions/README.md) |
| Recursion | 19 | 5 | 4 | [Question-wise roadmap](05_recursion/questions/README.md) |
| **Total** | **171** | **29** | **38** | **238 entries** |

*Complexity has 80 analysis exercises arranged in six levels rather than the three coding-practice stages. Work through the basic levels first and revisit advanced exercises alongside their prerequisites.*

- **Stage A:** Learn each chapter's essential patterns and solve its must-do questions.
- **Stage B:** Strengthen weak patterns, compare alternative solutions and revisit mistakes.
- **Stage C:** Return to cross-topic questions after learning their prerequisites in later phases.

The first two stages plus the complexity exercises account for 200 question entries. Use this as a roadmap, not a rigid completion deadline. Repeated questions can be checked off once you can independently explain the new pattern.

## 4. Study workflow for every chapter

1. **Understand:** Read the relevant concept notebook. State the input contract, invariant and edge cases.
2. **Trace:** Draw a small dry run and predict what the code will do before executing it.
3. **Attempt:** Write a straightforward solution independently before opening the practice solution.
4. **Optimize:** Identify repeated work or unnecessary storage. Compare meaningful alternatives.
5. **Verify:** Run the supplied assertions and add your own edge cases. Explain correctness and time/auxiliary-space costs.
6. **Explain:** Practise the interview pitch in your own simple English; do not memorize it word for word.
7. **Revise:** Use the chapter cheat sheet, record mistakes, and solve unfamiliar variations.

Coding practice follows the [five-section study standard](../00_guide/dsa_study_format.md): problem understanding, brute force, better approach where applicable, recommended solution with dry run and complexity, and a one-paragraph interview pitch. Meaningful implementations share one executable code cell per question. Complexity practice instead focuses on deriving time and space bounds.

## 5. Quick revision links

| Chapter | Start here | Revision |
|---|---|---|
| Complexity | [Introduction](01_time_and_space_complexity/00_intro.ipynb) | [Cheat sheet](01_time_and_space_complexity/08_detailed_revision_cheatsheet.ipynb) |
| Arrays | [Array and Python list basics](02_arrays/concepts/00_array_and_python_list_basics.ipynb) | [Cheat sheet](02_arrays/concepts/06_detailed_revision_cheatsheet.ipynb) |
| Strings | [String and Python basics](03_strings/concepts/00_string_and_python_basics.ipynb) | [Cheat sheet](03_strings/concepts/08_detailed_revision_cheatsheet.ipynb) |
| Hashing | [Hashing and Python basics](04_hashing/concepts/00_hashing_and_python_basics.ipynb) | [Cheat sheet](04_hashing/concepts/08_detailed_revision_cheatsheet.ipynb) |
| Recursion | [Recursion and Python basics](05_recursion/concepts/00_recursion_and_python_basics.ipynb) | [Cheat sheet](05_recursion/concepts/07_detailed_revision_cheatsheet.ipynb) |

## 6. How to know you are ready

- [ ] Derive complexity for loops, recursive calls, Python operations and output generation.
- [ ] Implement array scans, stable compaction, subarray algorithms and matrix traversal.
- [ ] Recognize string frequency, two-pointer, window and palindrome patterns.
- [ ] Choose a suitable hash key and state, and explain update order and expected costs.
- [ ] Write a recursive contract, base case, progress condition and combine step.
- [ ] Solve unfamiliar variations without relying on memorized solutions.
- [ ] Run the relevant executable examples, verify edge cases and explain your reasoning aloud.

Notebook structure, coverage and links can be checked separately from runtime correctness. The supplied assertions are useful tests, not proof that every possible input is covered. Run the notebooks locally before treating an implementation as verified.

## 7. Next phase

Once the core patterns are comfortable, move to [Phase 02 — Core Problem-Solving Patterns](../02_core_problem_solving_patterns/README.md), beginning with [Sorting](../02_core_problem_solving_patterns/01_sorting/). Revisit deferred questions as you learn their prerequisites.

[Return to full DSA roadmap](../README.md)
