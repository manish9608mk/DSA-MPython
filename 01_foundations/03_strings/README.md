# Strings in Python — DSA learning roadmap

## 1. Concept study order

| Order | Notebook | What to learn |
|---|---|---|
| 00 | [string and python basics](concepts/00_string_and_python_basics.ipynb) | Start from zero: text, indexing, slicing, methods, immutability, ASCII/Unicode, basic drills. |
| 01 | [traversal and string building](concepts/01_traversal_and_string_building.ipynb) | Scan invariants, filtering, reversal, word boundaries, prefixes and subsequences. |
| 02 | [frequency counting and hashing](concepts/02_frequency_counting_and_hashing.ipynb) | Dictionary, Counter, 26-slot counts, two-way mapping, canonical signatures and correctness. |
| 03 | [two pointers and sliding window](concepts/03_two_pointers_and_sliding_window.ipynb) | Fixed windows, distinct windows, exact/historical replacement, anagram counts and minimum-cover dry runs. |
| 04 | [palindromes and manacher](concepts/04_palindromes_and_manacher.ipynb) | Opposite pointers, odd/even centers, count and construct palindromes; advanced linear method with radius mapping. |
| 05 | [pattern matching kmp z rabin karp](concepts/05_pattern_matching_kmp_z_rabin_karp.ipynb) | Naive matching, LPS, KMP, Z-box tracing, verified rolling hash, borders, periods and rotations. |
| 06 | [parsing and simulation](concepts/06_parsing_and_simulation.ipynb) | ATOI, reusable digit carry, multiplication, long version comparison, runs, zigzag and edge cases. |
| 07 | [unicode regex and python toolkit](concepts/07_unicode_regex_and_python_toolkit.ipynb) | Unicode, bytes, normalization, casefold, regex and practical methods. |
| 08 | [detailed revision cheatsheet](concepts/08_detailed_revision_cheatsheet.ipynb) | Patterns, invariants, complexity, traps and independent self-test. |

Read 00 first, then 01–06 in sequence with corresponding practice. Notebook 07 is optional context for real-world text/Unicode and useful Python methods. Use 08 for revision. Learn center expansion before Manacher and naive search before KMP. Hashing, sliding window, stack and DP have dedicated later chapters; revisit harder applications after learning them.

## 2. Practice questions

[Open the complete question index](questions/README.md) for problem links, approach cues and related concepts.

| Practice group | Questions |
|---|---:|
| Must-do | 23 |
| Strengthening | 10 |
| Advanced / prerequisites | 7 |

These are not required for the first pass through strings. Revisit them after the named prerequisite. Some concept notebooks introduce the techniques early; do not get stuck on a hard problem while learning basic string operations.

## 3. Revision notes

Use notebook 08 to revise. Manacher and advanced matching are extensions; learn the simpler patterns first.

[Back to Foundations](../README.md)

Next: Hashing, then Recursion.

[Repository-wide DSA study format](../../00_guide/dsa_study_format.md)
