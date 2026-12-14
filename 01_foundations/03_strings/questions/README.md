# Strings — Practice roadmap and question checklist

**38 questions · 10 focused notebooks · 119 complete Python implementations.** Each question has the same five-section interview format as Arrays. Only meaningful alternatives are included; methods with identical asymptotic bounds may teach different trade-offs.

[Back to Strings concept roadmap](../README.md)

## Stage A — 23 must-do questions

### 1. Scanning and construction

Read concept notebook(s) 01 first.

- [ ] [Q01 — Reverse String (LC 344, mutable list)](01_scanning_and_construction.ipynb) — In-place reversal and mutation contract.
- [ ] [Q02 — Merge Strings Alternately (LC 1768)](01_scanning_and_construction.ipynb) — Alternating construction without repeated copying.
- [ ] [Q03 — Reverse Words in a String (LC 151)](01_scanning_and_construction.ipynb) — Word boundaries and whitespace normalization.
- [ ] [Q04 — Reverse Words III (LC 557)](01_scanning_and_construction.ipynb) — Reverse inside each word; preserve spaces.

### 2. Two pointers and subsequences

Read concept notebook(s) 01, 03 first.

- [ ] [Q05 — Valid Palindrome (LC 125)](02_two_pointers_and_prefix.ipynb) — Skip punctuation and compare opposite ends.
- [ ] [Q06 — Reverse Vowels (LC 345)](02_two_pointers_and_prefix.ipynb) — Selective swaps without moving other characters.
- [ ] [Q07 — Longest Common Prefix (LC 14)](02_two_pointers_and_prefix.ipynb) — Find the longest shared prefix by column.
- [ ] [Q08 — Is Subsequence (LC 392)](02_two_pointers_and_prefix.ipynb) — Forward match pointer; order without continuity.

### 3. Frequency and signatures

Read concept notebook(s) 02 first.

- [ ] [Q09 — Valid Anagram (LC 242)](03_frequency_and_signatures.ipynb) — Compare counts instead of order.
- [ ] [Q10 — First Unique Character (LC 387)](03_frequency_and_signatures.ipynb) — Count first, scan original positions second.
- [ ] [Q11 — Isomorphic Strings (LC 205)](03_frequency_and_signatures.ipynb) — Enforce a two-way mapping.
- [ ] [Q12 — Group Anagrams (LC 49)](03_frequency_and_signatures.ipynb) — Group words by a hashable canonical key.

### 4. Palindrome patterns

Read concept notebook(s) 04 first.

- [ ] [Q13 — Valid Palindrome II (LC 680)](04_palindrome_patterns.ipynb) — On first mismatch, test only two deletions.
- [ ] [Q14 — Longest Palindromic Substring (LC 5)](04_palindrome_patterns.ipynb) — Derive odd/even center expansion; Manacher optional first time.
- [ ] [Q15 — Palindromic Substrings (LC 647)](04_palindrome_patterns.ipynb) — Count every successful expansion.
- [ ] [Q16 — Longest Palindrome Constructible (LC 409)](04_palindrome_patterns.ipynb) — Pair matching letters, allow one center.

### 5. Window basics

Read concept notebook(s) 03 first.

- [ ] [Q17 — Longest Substring Without Repeating Characters (LC 3)](05_sliding_window_foundations.ipynb) — Maintain unique characters and a forward-moving left pointer.
- [ ] [Q18 — Maximum Vowels in a Substring (LC 1456)](05_sliding_window_foundations.ipynb) — Update a fixed window by adding and removing one letter.

### 6. Pattern matching

Read concept notebook(s) 05 first.

- [ ] [Q24 — Find First Occurrence (LC 28)](07_pattern_matching.ipynb) — Compare naive search, built-in, Z and KMP.
- [ ] [Q25 — Repeated Substring Pattern (LC 459)](07_pattern_matching.ipynb) — Use the last LPS value to test repetition.

### 7. Parsing and simulation

Read concept notebook(s) 06 first.

- [ ] [Q28 — String to Integer (LC 8)](08_parsing_and_number_strings.ipynb) — Follow parsing order and clamp safely.
- [ ] [Q29 — Add Strings (LC 415)](08_parsing_and_number_strings.ipynb) — Right-to-left digit carry.
- [ ] [Q32 — String Compression (LC 443)](09_simulation_and_runs.ipynb) — Read/write pointers and consecutive run counts.

## Stage B — 9 strengthening questions

### 1. Sliding-window variations

Review concept notebook(s) 03.

- [ ] [Q19 — Longest Repeating Character Replacement (LC 424)](05_sliding_window_foundations.ipynb) — Derive replacement count from window length minus maximum frequency.
- [ ] [Q20 — Permutation in String (LC 567)](05_sliding_window_foundations.ipynb) — Compare fixed-window counts with a pattern.
- [ ] [Q21 — Find All Anagrams in a String (LC 438)](06_advanced_substring_windows.ipynb) — Report overlapping anagram-window indices.

### 2. Periodicity and arithmetic

Review concept notebook(s) 05, 06.

- [ ] [Q26 — Rotate String (LC 796)](07_pattern_matching.ipynb) — Reduce rotations to a substring search.
- [ ] [Q30 — Add Binary (LC 67)](08_parsing_and_number_strings.ipynb) — Reuse carry logic in base two.
- [ ] [Q31 — Multiply Strings (LC 43)](08_parsing_and_number_strings.ipynb) — Accumulate digit products in result slots.
- [ ] [Q33 — Compare Version Numbers (LC 165)](09_simulation_and_runs.ipynb) — Compare numeric revisions without huge integer conversion.
- [ ] [Q34 — Zigzag Conversion (LC 6)](09_simulation_and_runs.ipynb) — Simulate rows and direction or use cycle indices.

### 3. Backward scanning

Review concept notebook(s) 01, 03.

- [ ] [Q36 — Backspace String Compare (LC 844)](10_cross_topic_interview_problems.ipynb) — Skip deleted characters without building two outputs.

## Stage C — 6 prerequisite-based applications

### After Sliding Window and Hashing

- [ ] [Q22 — Minimum Window Substring (LC 76)](06_advanced_substring_windows.ipynb) — Minimum Window Substring: shrink while all required occurrences are covered.
- [ ] [Q23 — Longest Substring with At Most K Distinct Characters](06_advanced_substring_windows.ipynb) — At most k distinct: maintain counts and remove zero-count keys.

### After KMP and palindrome patterns

- [ ] [Q27 — Shortest Palindrome (LC 214) — advanced](07_pattern_matching.ipynb) — Shortest Palindrome: derive the longest palindromic prefix. Stretch problem.

### After Stack

- [ ] [Q35 — Valid Parentheses (LC 20)](10_cross_topic_interview_problems.ipynb) — Valid Parentheses: last-opened bracket must close first.

### After Dynamic Programming

- [ ] [Q37 — Longest Common Subsequence (LC 1143) — DP](10_cross_topic_interview_problems.ipynb) — LCS: prefix states and rolling rows.
- [ ] [Q38 — Edit Distance (LC 72) — DP](10_cross_topic_interview_problems.ipynb) — Edit Distance: insertion, deletion and replacement transitions.

## Completion rule

Tick a question only when you can independently write a valid solution, explain why it works, state complexity, and test edge cases. The code cells include assertions; execute them and add your own tests. Use the single English interview paragraph as a speaking guide, not a script to memorize. Brute-force or exponential solutions are for tiny tests only.

[Revision cheat sheet](../concepts/08_detailed_revision_cheatsheet.ipynb) · [Full concept roadmap](../README.md)


[Repository-wide DSA study format](../../../00_guide/dsa_study_format.md)
