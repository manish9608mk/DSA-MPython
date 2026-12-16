# Phase 01 — Foundations

Build the foundations of data structures and algorithms in Python before moving to specialized problem-solving patterns. Learn to derive a solution, prove why it works, implement it independently, and analyze its cost.

**6 chapters (including Python prerequisites) · 53 concept/revision notebooks · 50 practice notebooks · 270 exercise entries**

[Full DSA roadmap](../README.md) | [Study format](../00_guide/dsa_study_format.md) | [Next phase](../02_core_problem_solving_patterns/README.md)

## 1. Recommended learning order

| Order | Chapter | Concepts / revision | Practice notebooks | Questions |
|---:|---|---:|---:|---:|
| 00 | [Python Fundamentals](00_python_fundamentals/README.md) | 12 | 6 | 30 |
| 01 | [Time & Space Complexity](01_time_and_space_complexity/00_intro.ipynb) | 8 | 1 | 80 |
| 02 | [Arrays](02_arrays/README.md) | 7 | 16 | 56 |
| 03 | [Strings](03_strings/README.md) | 9 | 11 | 40 |
| 04 | [Hashing](04_hashing/README.md) | 9 | 9 | 36 |
| 05 | [Recursion](05_recursion/README.md) | 8 | 7 | 28 |
| **Total** | | **53** | **50** | **270** |

If you are new to programming, begin with Python Fundamentals. If you already know Python, use its revision notebook or start with complexity analysis. Then work through the chapters in order. Each chapter's roadmap explains which concepts to read before its practice groups. Some problems appear in more than one chapter to teach different patterns; the counts are question entries, not distinct online-judge problems.

## 2. What you will learn

| Chapter | Essential skills | Advanced previews |
|---|---|---|
| Python Fundamentals | First programs, operators, conditions, loops, functions, sequences, maps/sets, references, classes, input/output and debugging | DSA standard-library tools and elementary algorithm reasoning |
| Complexity | Big-O, Theta, Omega, loop analysis, peak auxiliary space, Python operation costs, recurrence relations, amortized analysis | Master theorem, output-sensitive bounds, benchmarking, TLE/MLE |
| Arrays | List operations and memory, scanning, running state, two pointers, compaction, subarrays, prefix/suffix, index placement, matrix traversal | Kadane variants, majority voting, next permutation, difference arrays, 2D prefix sums |
| Strings | Immutability, construction, frequency counts, subsequences, two pointers, windows, palindrome expansion, parsing | KMP, Z algorithm, Manacher, rolling hash, Unicode and regex |
| Hashing | Dictionary and set, direct addressing, frequencies, complements, canonical keys, prefix maps, collision handling | Prefix XOR, exactly-k windows, probing, rehashing, rolling hash |
| Recursion | Contracts, base cases, progress, call stack, return flow, induction, recursion trees, divide and conquer | Memoization, subsets, permutations, combinations, backtracking and DP previews |

Advanced previews build intuition for later chapters; do not treat them as requirements to master the entire advanced syllabus now.

## 3. Practice priorities

| Chapter | Must-do | Strengthening | Advanced / prerequisites | Practice roadmap |
|---|---:|---:|---:|---|
| Python Fundamentals | — | — | — | [30 programming drills](00_python_fundamentals/questions/README.md) |
| Complexity | 80* | — | — | [80 analysis exercises](01_time_and_space_complexity/07_practice_questions_with_solutions.ipynb) |
| Arrays | 27 | 8 | 21 | [Question-wise roadmap](02_arrays/questions/README.md) |
| Strings | 23 | 10 | 7 | [Question-wise roadmap](03_strings/questions/README.md) |
| Hashing | 22 | 7 | 7 | [Question-wise roadmap](04_hashing/questions/README.md) |
| Recursion | 19 | 5 | 4 | [Question-wise roadmap](05_recursion/questions/README.md) |
| **DSA / complexity subtotal** | **171** | **30** | **39** | **240 entries + 30 Python drills = 270** |

*Complexity has 80 analysis exercises arranged in six levels rather than the three coding-practice categories. Work through the basic levels first and revisit advanced exercises alongside their prerequisites.*

- **Must-do:** Learn each chapter's essential patterns and solve its must-do questions.
- **Strengthening:** Strengthen weak patterns, compare alternative solutions and revisit mistakes.
- **Advanced / prerequisites:** Return to cross-topic questions after learning their prerequisites in later phases.

The 30 Python drills are separate beginner exercises, not classified into DSA practice categories. The original DSA and complexity practice counts are unchanged.

## 4. Study approach

Follow the shared [DSA study format](../00_guide/dsa_study_format.md).

## 5. Quick revision links

| Chapter | Start here | Revision |
|---|---|---|
| Python Fundamentals | [First program](00_python_fundamentals/concepts/00_first_program_and_notebooks.ipynb) | [Cheat sheet](00_python_fundamentals/concepts/11_detailed_revision_cheatsheet.ipynb) |
| Complexity | [Introduction](01_time_and_space_complexity/00_intro.ipynb) | [Cheat sheet](01_time_and_space_complexity/08_detailed_revision_cheatsheet.ipynb) |
| Arrays | [Array and Python list basics](02_arrays/concepts/00_array_and_python_list_basics.ipynb) | [Cheat sheet](02_arrays/concepts/06_detailed_revision_cheatsheet.ipynb) |
| Strings | [String and Python basics](03_strings/concepts/00_string_and_python_basics.ipynb) | [Cheat sheet](03_strings/concepts/08_detailed_revision_cheatsheet.ipynb) |
| Hashing | [Hashing and Python basics](04_hashing/concepts/00_hashing_and_python_basics.ipynb) | [Cheat sheet](04_hashing/concepts/08_detailed_revision_cheatsheet.ipynb) |
| Recursion | [Recursion and Python basics](05_recursion/concepts/00_recursion_and_python_basics.ipynb) | [Cheat sheet](05_recursion/concepts/07_detailed_revision_cheatsheet.ipynb) |

## 6. Next phase

Once the core patterns are comfortable, move to [Phase 02 — Core Problem-Solving Patterns](../02_core_problem_solving_patterns/README.md), beginning with [Sorting](../02_core_problem_solving_patterns/01_sorting/). Revisit deferred questions as you learn their prerequisites.

[Return to full DSA roadmap](../README.md)
