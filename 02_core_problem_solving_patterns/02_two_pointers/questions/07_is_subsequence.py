"""
392. IS SUBSEQUENCE
LeetCode: https://leetcode.com/problems/is-subsequence/
Difficulty: Easy

PROBLEM
Given two strings s and t, return true if s is a subsequence of t, and false otherwise. A subsequence is a new string formed from the original string by deleting some (possibly none) of the characters without changing the relative order of the remaining characters.

Example 1: s = "abc", t = "ahbgdc" -> true
Example 2: s = "axc", t = "ahbgdc" -> false
Constraints: 0 <= s.length <= 100, 0 <= t.length <= 10^4, lowercase letters.
Follow-up: if there are many incoming strings s1, s2, ..., sk (k >= 10^9) and you must check each against the same t, how would you change your code?

PATTERN
Two Pointers on two strings (a matcher that only moves forward in both)

APPROACH 1 — DYNAMIC PROGRAMMING (LONGEST COMMON SUBSEQUENCE)
s is a subsequence of t exactly when LCS(s, t) == len(s). Fill the classical LCS table.
Time O(|s| * |t|), space O(|s| * |t|).

APPROACH 2 — TWO POINTERS (OPTIMAL FOR ONE QUERY)
Walk through t with a pointer; keep a pointer i in s that points to the next character of s still to be matched. When t[j] == s[i], advance i. At the end s is a subsequence if i == len(s).
Time O(|t|), space O(1).

APPROACH 3 — ITERATOR TRICK
Create it = iter(t) and check all(ch in it for ch in s). The 'in' on an iterator consumes it up to the match, which is exactly the two pointer scan.
Time O(|t|), space O(1).

APPROACH 4 — FOLLOW-UP: PRECOMPUTE POSITIONS + BINARY SEARCH
Store for each character the sorted list of its positions in t. For each query keep prev (the last matched position) and use bisect to find the first position greater than prev for the next character.
Preprocessing O(|t|); each query O(|s| log |t|).

DRY RUN
s="abc", t="ahbgdc": a matches t[0], then h, b -> match (i=2), g, d, c -> match (i=3). i == 3 == len(s) -> true.

EDGE CASES
- s is empty -> true for any t.
- t is empty and s is not -> false.
- Both empty -> true.
- s longer than t -> false.

COMPLEXITY
Two pointers: O(|t|) time, O(1) space. For many queries: O(|s| log |t|) per query after O(|t|) preprocessing.

INTERVIEW EXPLANATION
"I walk through t once and keep a pointer into s. Whenever the current character of t equals s[i], I advance i. Matching as early as possible is always safe, because it leaves the most characters of t for the rest. At the end s is a subsequence if i reached the end of s. It is O(|t|) time and O(1) space. For many queries on the same t I would store the positions of each character and binary search the next position."

COMMON MISTAKES
- Mixing up subsequence (not contiguous) and substring (contiguous).
- Moving the pointer in s when characters do not match.
- Not handling the empty s case.


DETAILED STUDY NOTES — READ THIS BEFORE CODING

CORE IDEA

To check if s is a subsequence of t we only need a left-to-right scan: each character of s must be found in t after the position of the previous one. A greedy earliest match is always optimal.


APPROACH ANALYSIS

APPROACH 1 — DYNAMIC PROGRAMMING (LONGEST COMMON SUBSEQUENCE)
s is a subsequence of t exactly when LCS(s, t) == len(s). Fill the classical LCS table.
Time O(|s| * |t|), space O(|s| * |t|).
Trade-off: Correct but heavy for this problem; it is a good way to see the connection with LCS.

APPROACH 2 — TWO POINTERS (OPTIMAL FOR ONE QUERY)
Walk through t with a pointer; keep a pointer i in s that points to the next character of s still to be matched. When t[j] == s[i], advance i. At the end s is a subsequence if i == len(s).
Time O(|t|), space O(1).
Trade-off: Greedy matching: matching a character as early as possible never hurts.

APPROACH 3 — ITERATOR TRICK
Create it = iter(t) and check all(ch in it for ch in s). The 'in' on an iterator consumes it up to the match, which is exactly the two pointer scan.
Time O(|t|), space O(1).
Trade-off: Very short and Pythonic; explain it carefully because it hides the pointers.

APPROACH 4 — FOLLOW-UP: PRECOMPUTE POSITIONS + BINARY SEARCH
Store for each character the sorted list of its positions in t. For each query keep prev (the last matched position) and use bisect to find the first position greater than prev for the next character.
Preprocessing O(|t|); each query O(|s| log |t|).
Trade-off: Best when there are very many queries against the same t.


WHY THE RECOMMENDED APPROACH WORKS

Exchange argument: if s can be matched using some positions in t, replacing each matched position by the earliest possible position after the previous match still works, because earlier positions leave a superset of remaining characters. The two pointer scan builds exactly this earliest matching, so it succeeds if and only if a matching exists.


STEP-BY-STEP THINKING

1. Define subsequence precisely (order kept, gaps allowed).
2. Match the characters of s one by one.
3. Scan t from left to right and advance in s only on a match.
4. Stop early if s is fully matched.
5. Return i == len(s).
6. Discuss the many-queries follow-up.


DRY RUN — DETAILED WALKTHROUGH

s = "axc", t = "ahbgdc"
t[0]=a matches s[0] -> i=1
t[1]=h vs s[1]=x no, t[2]=b no, t[3]=g no, t[4]=d no, t[5]=c no
i = 1 != 3 -> false

Follow-up with positions: t = "ahbgdc" -> pos = {a:[0], h:[1], b:[2], g:[3], d:[4], c:[5]}
Query s = "abc": prev=-1. a -> first pos > -1 is 0. b -> first pos > 0 is 2. c -> first pos > 2 is 5 -> true.


EDGE CASES TO TEST

- s is empty -> true for any t.
- t is empty and s is not -> false.
- Both empty -> true.
- s longer than t -> false.
- Repeated letters: s='aaaa', t='aaa' -> false.
- Letters of s present in t but in the wrong order.


COMMON INTERVIEW MISTAKES

1. Mixing up subsequence (not contiguous) and substring (contiguous).
2. Moving the pointer in s when characters do not match.
3. Not handling the empty s case.
4. Using the DP when two pointers are enough.


REUSABLE PATTERN TEMPLATE

i = 0
for ch in t:
    if i < len(s) and s[i] == ch:
        i += 1
return i == len(s)


COMPLEXITY ANALYSIS

DP: O(|s| * |t|) time and space. Two pointers and the iterator trick: O(|t|) time, O(1) space. Precomputed positions: O(|t|) once, then O(|s| log |t|) per query, which is far cheaper than O(|t|) per query when |s| is small and k is huge.


INTERVIEW EXPLANATION — SAY THIS OUT LOUD

"I walk through t once and keep a pointer into s. Whenever the current character of t equals s[i], I advance i. Matching as early as possible is always safe, because it leaves the most characters of t for the rest. At the end s is a subsequence if i reached the end of s. It is O(|t|) time and O(1) space. For many queries on the same t I would store the positions of each character and binary search the next position."


PATTERN MEMORY

Subsequence check = a single forward scan of the longer string with a pointer into the shorter one. Many queries on the same text = positions per character + binary search.


REVISION CHECKLIST

[ ] Explain why greedy matching is safe.
[ ] Handle empty s.
[ ] Do not confuse with substring.
[ ] Know the iterator trick.
[ ] Explain the many-queries follow-up with bisect.


INTERVIEW SOLUTION SELECTION

INTERVIEW BEST SOLUTION: Two pointers for a single query, and the positions + binary search design for the many-queries follow-up.

ADDITIONAL IMPLEMENTATION: The LCS DP, the iterator trick and the follow-up matcher class are implemented and checked against the two pointer solution.

"""

import random
from collections import Counter
from bisect import bisect_left, bisect_right


def is_subsequence(s: str, t: str) -> bool:
    i = 0
    for ch in t:
        if i < len(s) and s[i] == ch:
            i += 1
    return i == len(s)


class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        return is_subsequence(s, t)


def run_tests() -> None:
    assert is_subsequence("abc", "ahbgdc") is True
    assert is_subsequence("axc", "ahbgdc") is False
    assert is_subsequence("", "ahbgdc") is True
    assert is_subsequence("a", "") is False
    assert is_subsequence("", "") is True
    assert is_subsequence("aaaa", "aaa") is False
    assert is_subsequence("ace", "abcde") is True
    print("All Is Subsequence test cases passed.")


# ADDITIONAL APPROACH IMPLEMENTATIONS
def is_subsequence_dp(s: str, t: str) -> bool:
    """O(|s| * |t|): s is a subsequence iff LCS(s, t) == len(s)."""
    dp = [[0] * (len(t) + 1) for _ in range(len(s) + 1)]
    for i in range(1, len(s) + 1):
        for j in range(1, len(t) + 1):
            if s[i - 1] == t[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    return dp[len(s)][len(t)] == len(s)


def is_subsequence_iterator(s: str, t: str) -> bool:
    """O(|t|): 'ch in it' consumes the iterator up to the match."""
    it = iter(t)
    return all(ch in it for ch in s)


class SubsequenceMatcher:
    """Follow-up: many queries against the same t."""

    def __init__(self, t: str) -> None:
        self.positions: dict[str, list[int]] = {}
        for index, ch in enumerate(t):
            self.positions.setdefault(ch, []).append(index)

    def check(self, s: str) -> bool:
        prev = -1
        for ch in s:
            places = self.positions.get(ch)
            if not places:
                return False
            j = bisect_right(places, prev)          # first position strictly after prev
            if j == len(places):
                return False
            prev = places[j]
        return True


def run_additional_tests() -> None:
    rng = random.Random(7)
    for _ in range(400):
        s = "".join(rng.choice("abc") for _ in range(rng.randint(0, 6)))
        t = "".join(rng.choice("abc") for _ in range(rng.randint(0, 12)))
        expected = is_subsequence_dp(s, t)
        assert is_subsequence(s, t) == expected
        assert is_subsequence_iterator(s, t) == expected
        assert SubsequenceMatcher(t).check(s) == expected
    print("DP, iterator, matcher and two-pointer Is Subsequence approaches passed (400 random tests).")


if __name__ == "__main__":
    run_tests()
    run_additional_tests()
