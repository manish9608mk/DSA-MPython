# Strings in Python — DSA learning roadmap

Self-study from Python string fundamentals to interview-ready patterns. **9 concept notebooks · 10 practice notebooks · 38 selected interview questions · 119 solution implementations**, plus introductory drills. All examples use Python 3 and the standard library.

This chapter follows the Arrays format: problem understanding and clarifying questions, brute force, better approach where useful, recommended/optimal approach, dry run, complete alternative implementations in one executable cell, shared assertions, and a single simple-English interview pitch.

## 1. Concept study order

| Order | Notebook | What to learn |
|---|---|---|
| 00 | [string and python basics](concepts/00_string_and_python_basics.ipynb) | Start from zero: text, indexing, slicing, methods, immutability, ASCII/Unicode, basic drills. |
| 01 | [traversal and string building](concepts/01_traversal_and_string_building.ipynb) | Scan invariants, filtering, reversal, word boundaries, prefixes and subsequences. |
| 02 | [frequency counting and hashing](concepts/02_frequency_counting_and_hashing.ipynb) | Dictionary, Counter, 26-slot counts, two-way mapping and canonical signatures. |
| 03 | [two pointers and sliding window](concepts/03_two_pointers_and_sliding_window.ipynb) | Fixed windows, distinct windows, replacement, anagram counts and minimum coverage. |
| 04 | [palindromes and manacher](concepts/04_palindromes_and_manacher.ipynb) | Opposite pointers, odd/even centers, count and construct palindromes; advanced linear method. |
| 05 | [pattern matching kmp z rabin karp](concepts/05_pattern_matching_kmp_z_rabin_karp.ipynb) | Naive matching, LPS, KMP, Z, verified rolling hash, periods and rotations. |
| 06 | [parsing and simulation](concepts/06_parsing_and_simulation.ipynb) | ATOI, digit carry, multiplication, versions, runs, zigzag and edge cases. |
| 07 | [unicode regex and python toolkit](concepts/07_unicode_regex_and_python_toolkit.ipynb) | Unicode, bytes, normalization, casefold, regex and practical methods. |
| 08 | [detailed revision cheatsheet](concepts/08_detailed_revision_cheatsheet.ipynb) | Patterns, invariants, complexity, traps and final revision. |

Read 00 first, then 01–06 in sequence with corresponding practice. Notebook 07 is optional context for real-world text/Unicode and useful Python methods. Use 08 for revision. Learn center expansion before Manacher and naive search before KMP. Hashing, sliding window, stack and DP have dedicated later chapters; revisit harder applications after learning them.

## 2. Must-do questions — 23

| Pattern | Questions in recommended order |
|---|---|
| Scanning and construction | [Q01 — Reverse String (LC 344, mutable list)](questions/01_scanning_and_construction.ipynb); [Q02 — Merge Strings Alternately (LC 1768)](questions/01_scanning_and_construction.ipynb); [Q03 — Reverse Words in a String (LC 151)](questions/01_scanning_and_construction.ipynb); [Q04 — Reverse Words III (LC 557)](questions/01_scanning_and_construction.ipynb) |
| Two pointers and subsequences | [Q05 — Valid Palindrome (LC 125)](questions/02_two_pointers_and_prefix.ipynb); [Q06 — Reverse Vowels (LC 345)](questions/02_two_pointers_and_prefix.ipynb); [Q07 — Longest Common Prefix (LC 14)](questions/02_two_pointers_and_prefix.ipynb); [Q08 — Is Subsequence (LC 392)](questions/02_two_pointers_and_prefix.ipynb) |
| Frequency and signatures | [Q09 — Valid Anagram (LC 242)](questions/03_frequency_and_signatures.ipynb); [Q10 — First Unique Character (LC 387)](questions/03_frequency_and_signatures.ipynb); [Q11 — Isomorphic Strings (LC 205)](questions/03_frequency_and_signatures.ipynb); [Q12 — Group Anagrams (LC 49)](questions/03_frequency_and_signatures.ipynb) |
| Palindrome patterns | [Q13 — Valid Palindrome II (LC 680)](questions/04_palindrome_patterns.ipynb); [Q14 — Longest Palindromic Substring (LC 5)](questions/04_palindrome_patterns.ipynb); [Q15 — Palindromic Substrings (LC 647)](questions/04_palindrome_patterns.ipynb); [Q16 — Longest Palindrome Constructible (LC 409)](questions/04_palindrome_patterns.ipynb) |
| Window basics | [Q17 — Longest Substring Without Repeating Characters (LC 3)](questions/05_sliding_window_foundations.ipynb); [Q18 — Maximum Vowels in a Substring (LC 1456)](questions/05_sliding_window_foundations.ipynb) |
| Pattern matching | [Q24 — Find First Occurrence (LC 28)](questions/07_pattern_matching.ipynb); [Q25 — Repeated Substring Pattern (LC 459)](questions/07_pattern_matching.ipynb) |
| Parsing and simulation | [Q28 — String to Integer (LC 8)](questions/08_parsing_and_number_strings.ipynb); [Q29 — Add Strings (LC 415)](questions/08_parsing_and_number_strings.ipynb); [Q32 — String Compression (LC 443)](questions/09_simulation_and_runs.ipynb) |

## 3. Strengthening questions — 9

- [Q19 — Longest Repeating Character Replacement (LC 424)](questions/05_sliding_window_foundations.ipynb) — Derive replacement count from window length minus maximum frequency.
- [Q20 — Permutation in String (LC 567)](questions/05_sliding_window_foundations.ipynb) — Compare fixed-window counts with a pattern.
- [Q21 — Find All Anagrams in a String (LC 438)](questions/06_advanced_substring_windows.ipynb) — Report overlapping anagram-window indices.
- [Q26 — Rotate String (LC 796)](questions/07_pattern_matching.ipynb) — Reduce rotations to a substring search.
- [Q30 — Add Binary (LC 67)](questions/08_parsing_and_number_strings.ipynb) — Reuse carry logic in base two.
- [Q31 — Multiply Strings (LC 43)](questions/08_parsing_and_number_strings.ipynb) — Accumulate digit products in result slots.
- [Q33 — Compare Version Numbers (LC 165)](questions/09_simulation_and_runs.ipynb) — Compare numeric revisions without huge integer conversion.
- [Q34 — Zigzag Conversion (LC 6)](questions/09_simulation_and_runs.ipynb) — Simulate rows and direction or use cycle indices.
- [Q36 — Backspace String Compare (LC 844)](questions/10_cross_topic_interview_problems.ipynb) — Skip deleted characters without building two outputs.

## 4. Later applications — 6

| Prerequisite | Questions |
|---|---|
| After Sliding Window and Hashing | [Q22 — Minimum Window Substring (LC 76)](questions/06_advanced_substring_windows.ipynb); [Q23 — Longest Substring with At Most K Distinct Characters](questions/06_advanced_substring_windows.ipynb) |
| After KMP and palindrome patterns | [Q27 — Shortest Palindrome (LC 214) — advanced](questions/07_pattern_matching.ipynb) |
| After Stack | [Q35 — Valid Parentheses (LC 20)](questions/10_cross_topic_interview_problems.ipynb) |
| After Dynamic Programming | [Q37 — Longest Common Subsequence (LC 1143) — DP](questions/10_cross_topic_interview_problems.ipynb); [Q38 — Edit Distance (LC 72) — DP](questions/10_cross_topic_interview_problems.ipynb) |

These are not required for the first pass through strings. Revisit them after the named prerequisite. Some concept notebooks introduce the techniques early; do not get stuck on a hard problem while learning basic string operations.

## 5. How to study independently

1. Read a concept, predict the code output, and run its examples.
2. Attempt the matching question without reading the answer. Write a correct baseline.
3. Identify repeated work and derive the invariant for an improved approach.
4. Code the recommended method, then compare with the supplied alternatives and assertions.
5. State time and auxiliary space, including string slicing and immutability costs. Explain the solution in your own simple English.
6. After the 32 foundation and strengthening questions, revise the cheat sheet and attempt 10–15 unseen problems using patterns you know. Revisit later applications as prerequisites are completed.

You do not need to memorize 119 functions. Understand why each approach works and when to choose it. A fixed question list cannot guarantee every possible interview problem.

## 6. Run and verify

Use VS Code's Python 3 notebook kernel (your existing virtual environment works; no third-party package required for the code examples). Run each notebook top to bottom. Included assertions cover representative and edge cases, but are not exhaustive. You can also execute all code cells with this standard-library-only check from the repository root:

```bash
python3 - <<'PY'
import json
from pathlib import Path
root = Path("01_foundations/03_strings")
for path in sorted(root.rglob("*.ipynb")):
    notebook = json.loads(path.read_text(encoding="utf-8"))
    namespace = {"__name__": "__main__"}
    for i, cell in enumerate(notebook["cells"], 1):
        if cell["cell_type"] == "code":
            exec(compile("".join(cell["source"]), f"{path}:cell{i}", "exec"), namespace)
    print("PASS:", path)
PY
```

The script stops at the first exception and identifies the notebook/cell in the traceback. Run normally, without Python's -O flag, so assertions execute.

**[Full question-by-question checklist](questions/README.md)** · [Back to Foundations](../README.md)

Next: Hashing, then Recursion.


[Repository-wide DSA study format](../../00_guide/dsa_study_format.md)
