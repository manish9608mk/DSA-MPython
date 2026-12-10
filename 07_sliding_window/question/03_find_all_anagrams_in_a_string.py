"""
03. FIND ALL ANAGRAMS IN A STRING
================================
LeetCode: 438
Difficulty: Medium
Pattern: Fixed-size Sliding Window + Character Frequency

PROBLEM
-------
Given two strings `s` and `p`, return a list of all starting indices in `s`
where the substring is an anagram of `p`.

An anagram contains exactly the same characters with exactly the same
frequencies, but the characters may appear in a different order.

EXAMPLE
-------
s = "cbaebabacd"
p = "abc"
Output: [0, 6]

Explanation:
- s[0:3] is "cba", which is an anagram of "abc".
- s[6:9] is "bac", which is also an anagram of "abc".

KEY OBSERVATION
---------------
Every anagram of p must have exactly len(p) characters. Therefore, every
candidate is a fixed-size window of length m = len(p).

We do not need to compare the order of characters. We only need to compare
character frequencies.

APPROACH 1: BRUTE FORCE
----------------------
Generate every substring of length m and compare its character frequency
Counter with the frequency Counter of p.

Time:  O((n - m + 1) * m) in a straightforward implementation
Space: O(m) for the substring/counter

APPROACH 2: FIXED WINDOW + FREQUENCY ARRAYS (OPTIMAL)
-----------------------------------------------------
The problem constraints use lowercase English letters, so a list of 26 counts
is enough.

1. Build the frequency array for p.
2. Build the frequency array for the first window of s (length m).
3. Compare the two arrays. If equal, record the window's starting index.
4. Slide one position: add the incoming character and subtract the outgoing
   character.
5. Compare the frequency arrays again.

Each comparison checks 26 entries. Since 26 is a constant, total time is O(n).

Time:  O(n * 26) = O(n)
Space: O(26) = O(1), excluding the returned answer list

IMPORTANT DETAILS
-----------------
- If len(p) > len(s), no answer is possible; return [].
- The window length must remain exactly len(p).
- The outgoing character is s[right - m].
- This implementation assumes lowercase English letters, as in the problem.

Run this file directly to execute the included tests.
"""

from collections import Counter
from typing import List


def find_anagrams_brute(s: str, p: str) -> List[int]:
    """Straightforward frequency-counter solution for comparison."""
    n, m = len(s), len(p)
    if m > n:
        return []

    target = Counter(p)
    answer = []

    for start in range(n - m + 1):
        if Counter(s[start : start + m]) == target:
            answer.append(start)

    return answer


def find_anagrams(s: str, p: str) -> List[int]:
    """Optimal fixed-size sliding window using 26-character frequency lists."""
    n, m = len(s), len(p)
    if m > n:
        return []

    target_count = [0] * 26
    window_count = [0] * 26

    # Build the pattern frequency and the first window frequency.
    for i in range(m):
        target_count[ord(p[i]) - ord("a")] += 1
        window_count[ord(s[i]) - ord("a")] += 1

    answer = []

    # Check the first window.
    if window_count == target_count:
        answer.append(0)

    # Slide the window across the remaining characters.
    for right in range(m, n):
        incoming_index = ord(s[right]) - ord("a")
        outgoing_index = ord(s[right - m]) - ord("a")

        window_count[incoming_index] += 1  # New character enters.
        window_count[outgoing_index] -= 1  # Old character leaves.

        start = right - m + 1
        if window_count == target_count:
            answer.append(start)

    return answer


class Solution:
    """LeetCode-compatible solution class."""

    def findAnagrams(self, s: str, p: str) -> List[int]:
        return find_anagrams(s, p)


def run_tests() -> None:
    test_cases = [
        ("cbaebabacd", "abc", [0, 6]),
        ("abab", "ab", [0, 1, 2]),
        ("aa", "bb", []),
        ("a", "a", [0]),
        ("a", "ab", []),
        ("baa", "aa", [1]),
    ]

    for s, p, expected in test_cases:
        actual = find_anagrams(s, p)
        assert actual == expected, (
            f"s={s!r}, p={p!r}: expected {expected}, got {actual}"
        )
        assert find_anagrams_brute(s, p) == expected

    print("All Find All Anagrams in a String tests passed.")


if __name__ == "__main__":
    run_tests()
