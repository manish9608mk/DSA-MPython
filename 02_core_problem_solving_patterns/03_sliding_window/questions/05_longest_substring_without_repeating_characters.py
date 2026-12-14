"""
05. LONGEST SUBSTRING WITHOUT REPEATING CHARACTERS
==================================================
LeetCode: 3
Difficulty: Medium
Pattern: Variable-size Sliding Window + Hash Set / Last-Seen Index

PROBLEM
-------
Given a string `s`, find the length of the longest substring that contains
no repeated characters.

A substring must be contiguous. You cannot skip characters.

EXAMPLE
-------
s = "abcabcbb"
Output: 3
Explanation: "abc" is a longest substring without repeating characters.

s = "bbbbb"
Output: 1
Explanation: Every valid substring contains just one "b".

s = "pwwkew"
Output: 3
Explanation: "wke" is a valid substring of length 3.

KEY OBSERVATION
---------------
The window is valid when every character appears at most once.
As we move right, if a repeated character enters the window, move left forward
until the repeated character is no longer inside the window.

APPROACH 1: BRUTE FORCE
----------------------
Start a substring at every index and keep adding characters until a repeated
character appears. Track the largest length.

Time:  O(n^2) average
Space: O(min(n, alphabet size))

APPROACH 2: SLIDING WINDOW WITH A SET
------------------------------------
Maintain a set of characters currently in the window.
- Add s[right] if it is not already in the set.
- While it is already present, remove s[left] and increment left.
- Update the best length using right - left + 1.

Time:  O(n) average: each character enters and leaves the set at most once.
Space: O(min(n, alphabet size))

APPROACH 3: LAST-SEEN INDEX (OPTIMAL, ONE-STEP SHRINK)
------------------------------------------------------
Maintain a dictionary mapping each character to the last index where it was
seen. When a repeated character is found inside the current window, jump left
directly to one position after its previous occurrence.

    left = max(left, last_seen[character] + 1)

The max is important: it prevents left from moving backward when the previous
occurrence is already outside the current window.

Time:  O(n)
Space: O(min(n, alphabet size))

DRY RUN
-------
s = "abba"
- Read a: window "a", best = 1
- Read b: window "ab", best = 2
- Read second b: previous b is inside; move left after previous b. Window "b".
- Read a: window "ba", best remains 2.
Answer = 2.

Run this file directly to execute the included tests.
"""

from typing import Dict


def length_of_longest_substring_brute(s: str) -> int:
    """Brute-force expansion from every starting position: O(n^2) time."""
    best = 0

    for start in range(len(s)):
        seen = set()
        for end in range(start, len(s)):
            if s[end] in seen:
                break
            seen.add(s[end])
            best = max(best, end - start + 1)

    return best


def length_of_longest_substring_set(s: str) -> int:
    """Variable sliding window using a set: O(n) average time."""
    left = 0
    seen = set()
    best = 0

    for right, character in enumerate(s):
        # Shrink until the incoming character is not duplicated.
        while character in seen:
            seen.remove(s[left])
            left += 1

        seen.add(character)
        best = max(best, right - left + 1)

    return best


def length_of_longest_substring(s: str) -> int:
    """Optimal last-seen-index solution: O(n) time and O(n) worst-case space."""
    last_seen: Dict[str, int] = {}
    left = 0
    best = 0

    for right, character in enumerate(s):
        # If this character was seen inside the current window, move left.
        if character in last_seen:
            left = max(left, last_seen[character] + 1)

        # Store the most recent index of this character.
        last_seen[character] = right

        # Current window is s[left:right + 1].
        best = max(best, right - left + 1)

    return best


class Solution:
    """LeetCode-compatible solution class."""

    def lengthOfLongestSubstring(self, s: str) -> int:
        return length_of_longest_substring(s)


def run_tests() -> None:
    test_cases = [
        ("abcabcbb", 3),
        ("bbbbb", 1),
        ("pwwkew", 3),
        ("", 0),
        (" ", 1),
        ("au", 2),
        ("abba", 2),
        ("dvdf", 3),
    ]

    for s, expected in test_cases:
        actual = length_of_longest_substring(s)
        assert actual == expected, (
            f"s={s!r}: expected {expected}, got {actual}"
        )
        assert length_of_longest_substring_set(s) == expected
        assert length_of_longest_substring_brute(s) == expected

    print("All Longest Substring Without Repeating Characters tests passed.")


if __name__ == "__main__":
    run_tests()
