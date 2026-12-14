"""
04. PERMUTATION IN STRING
=========================
LeetCode: 567
Difficulty: Medium
Pattern: Fixed-size Sliding Window + Character Frequency

PROBLEM
-------
Given two strings `s1` and `s2`, return True if s2 contains a substring that
is a permutation of s1. Otherwise, return False.

A permutation is any rearrangement of the same characters. For example,
"ab", "ba" and "a b" without the space have the same character frequencies.

EXAMPLE
-------
s1 = "ab"
s2 = "eidbaooo"
Output: True

Explanation: The substring "ba" appears in s2 and is a permutation of "ab".

s1 = "ab"
s2 = "eidboaoo"
Output: False

KEY OBSERVATION
---------------
A permutation of s1 must have exactly len(s1) characters. So we only need to
inspect fixed-size windows of s2 with that length.

Two strings are anagrams/permutations of one another exactly when their
character-frequency counts match.

APPROACH 1: BRUTE FORCE
----------------------
For each substring of s2 with length len(s1), build its frequency Counter and
compare it with the frequency Counter of s1.

Time:  O((n - m + 1) * m) in a straightforward implementation
Space: O(m)

APPROACH 2: FIXED WINDOW + FREQUENCY ARRAYS (OPTIMAL)
-----------------------------------------------------
Use two arrays of 26 counts because the input contains lowercase English
letters.

1. If s1 is longer than s2, return False immediately.
2. Build the required frequency array for s1.
3. Build the frequency array for the first len(s1) characters of s2.
4. If the arrays match, return True.
5. Slide the window: add the entering character and remove the leaving one.
6. Compare the arrays after each slide. Return True on the first match.
7. If no window matches, return False.

Time:  O(n * 26) = O(n)
Space: O(26) = O(1)

DRY-RUN IDEA
------------
s1 = "ab", s2 = "eidbaooo"
Window size = 2.

The windows are: "ei", "id", "db", "ba", ...
When the window becomes "ba", its counts are a:1 and b:1, exactly matching
s1, so the answer is True.

Run this file directly to execute the included tests.
"""

from collections import Counter


def check_inclusion_brute(s1: str, s2: str) -> bool:
    """Straightforward frequency-counter solution for comparison."""
    m, n = len(s1), len(s2)
    if m > n:
        return False

    target = Counter(s1)
    for start in range(n - m + 1):
        if Counter(s2[start : start + m]) == target:
            return True

    return False


def check_inclusion(s1: str, s2: str) -> bool:
    """Optimal fixed-size sliding window using 26-character frequency lists."""
    m, n = len(s1), len(s2)
    if m > n:
        return False

    target_count = [0] * 26
    window_count = [0] * 26

    # Count characters required by s1 and characters in the first s2 window.
    for i in range(m):
        target_count[ord(s1[i]) - ord("a")] += 1
        window_count[ord(s2[i]) - ord("a")] += 1

    if target_count == window_count:
        return True

    # Slide the window. Its length always remains m.
    for right in range(m, n):
        incoming_index = ord(s2[right]) - ord("a")
        outgoing_index = ord(s2[right - m]) - ord("a")

        window_count[incoming_index] += 1
        window_count[outgoing_index] -= 1

        if target_count == window_count:
            return True

    return False


class Solution:
    """LeetCode-compatible solution class."""

    def checkInclusion(self, s1: str, s2: str) -> bool:
        return check_inclusion(s1, s2)


def run_tests() -> None:
    test_cases = [
        ("ab", "eidbaooo", True),
        ("ab", "eidboaoo", False),
        ("a", "a", True),
        ("abc", "bbbca", True),
        ("abc", "ab", False),
        ("adc", "dcda", True),
        ("hello", "ooolleoooleh", False),
    ]

    for s1, s2, expected in test_cases:
        actual = check_inclusion(s1, s2)
        assert actual is expected, (
            f"s1={s1!r}, s2={s2!r}: expected {expected}, got {actual}"
        )
        assert check_inclusion_brute(s1, s2) is expected

    print("All Permutation in String tests passed.")


if __name__ == "__main__":
    run_tests()
