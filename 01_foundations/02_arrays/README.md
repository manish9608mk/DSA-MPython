# Arrays in Python — DSA learning roadmap

## 1. Concept study order

| Order | Notebook | What to learn |
|---|---|---|
| 00 | [array and python list basics](concepts/00_array_and_python_list_basics.ipynb) | Start here: traditional arrays vs Python lists, syntax, indexing, copying, methods and basic drills. |
| 01 | [array foundations and python lists](concepts/01_array_foundations_and_python_lists.ipynb) | Memory, operation costs, amortized append and scan invariants. |
| 02 | [scanning two pointers and in place](concepts/02_scanning_two_pointers_and_in_place.ipynb) | Running state, generalized compaction, backward merge, rotation, partition, sorted squares, next permutation and majority-II. |
| 03 | [subarrays prefix suffix and kadane](concepts/03_subarrays_prefix_suffix_and_kadane.ipynb) | Contiguous subarrays, prefix/suffix products, Kadane variants, maximum product, fixed windows and difference-array preview. |
| 04 | [index as hash and cyclic placement](concepts/04_index_as_hash_and_cyclic_placement.ipynb) | Sign marking, bounded IDs, XOR and cyclic placement. |
| 05 | [matrices and 2d arrays](concepts/05_matrices_and_2d_arrays.ipynb) | Matrix boundaries, rotation, traversal, sorted search contracts and 2D prefix queries. |
| 06 | [detailed revision cheatsheet](concepts/06_detailed_revision_cheatsheet.ipynb) | Revision: formulas, invariants, additional pattern templates, complexity traps and self-test. |

Study 00 and 01 first. Then read 02–05 in order, completing the matching practice groups as you go. Use 06 for revision after practice. Notebook 00 uses only the standard library; NumPy is optional context, not an interview requirement.

## 2. Practice questions

[Open the complete question index](questions/README.md) for problem links, approach cues and related concepts.

| Practice group | Questions |
|---|---:|
| Must-do | 27 |
| Strengthening | 8 |
| Advanced / prerequisites | 21 |

Do not skip these forever: revisit them as each prerequisite is completed. In particular, Two Sum, Container With Most Water, 3Sum, rotated-array search and Subarray Sum Equals K are valuable cross-topic interview exercises. Q46 is optional advanced DP.

## 3. Revision notes

If you are stuck, revise the relevant concept, redo the question without notes, and try a fresh variation. Completing a fixed number of problems does not guarantee that you can solve every array problem. Mastery means transferring the idea to unfamiliar inputs and problem statements.

[Back to Foundations](../README.md)

Next: Strings, Hashing and Recursion, followed by the dedicated core problem-solving patterns.
