"""
1768. MERGE STRINGS ALTERNATELY
LeetCode: https://leetcode.com/problems/merge-strings-alternately/
Difficulty: Easy

PROBLEM
You are given two strings word1 and word2. Merge them by adding letters in alternating order, starting with word1. If one string is longer than the other, append the extra letters at the end of the merged string.

Example 1: word1 = "abc", word2 = "pqr" -> "apbqcr"
Example 2: word1 = "ab", word2 = "pqrs" -> "apbqrs"
Example 3: word1 = "abcd", word2 = "pq" -> "apbqcd"
Constraints: 1 <= word1.length, word2.length <= 100, lowercase English letters.

PATTERN
Two Pointers on two strings (one pointer per string)

APPROACH 1 — INDEX LOOP OVER THE LONGER LENGTH
Loop i from 0 to max(len1, len2)-1. If i < len1 append word1[i]; if i < len2 append word2[i].
Time O(n+m), space O(n+m).

APPROACH 2 — TWO POINTERS WITH A WHILE LOOP (OPTIMAL)
Keep i for word1 and j for word2. While both have letters, append one from each. Then append the remainder of whichever string is left.
Time O(n+m), space O(n+m).

APPROACH 3 — ITERTOOLS ZIP_LONGEST
Use zip_longest with an empty fill value and join the pairs.
Time O(n+m), space O(n+m).

DRY RUN
"ab" and "pqrs": take a, p, b, q. word1 is finished, append the rest of word2: "rs" -> "apbqrs".

EDGE CASES
- Equal lengths.
- word1 longer than word2 and the reverse.
- Length 1 strings.
- Make sure the result starts with word1's letter.

COMPLEXITY
O(n + m) time and O(n + m) space for the output; the pointers only move forward.

INTERVIEW EXPLANATION
"I use one pointer per string. While both strings have letters I append one from each, always starting with word1. When one runs out, I append the remainder of the other. Each letter is visited once, so it is O(n + m)."

COMMON MISTAKES
- Starting with word2.
- Forgetting to append the remainder of the longer string.
- Indexing past the end of the shorter string.


DETAILED STUDY NOTES — READ THIS BEFORE CODING

CORE IDEA

Two sequences are consumed in lockstep. When one is exhausted the other is simply appended, so the logic is a merge without any comparison.


APPROACH ANALYSIS

APPROACH 1 — INDEX LOOP OVER THE LONGER LENGTH
Loop i from 0 to max(len1, len2)-1. If i < len1 append word1[i]; if i < len2 append word2[i].
Time O(n+m), space O(n+m).
Trade-off: Very short and hard to get wrong; it is the same as two pointers that always move together.

APPROACH 2 — TWO POINTERS WITH A WHILE LOOP (OPTIMAL)
Keep i for word1 and j for word2. While both have letters, append one from each. Then append the remainder of whichever string is left.
Time O(n+m), space O(n+m).
Trade-off: Shows the two-pointer pattern explicitly, and generalizes to merging sorted strings.

APPROACH 3 — ITERTOOLS ZIP_LONGEST
Use zip_longest with an empty fill value and join the pairs.
Time O(n+m), space O(n+m).
Trade-off: Pythonic one-liner, good to know but interviewers may want the manual version.


WHY THE RECOMMENDED APPROACH WORKS

At each step the next output letter is the next unused letter of word1 followed by the next unused letter of word2. This continues while both have unused letters. When the shorter one is used up, the problem states that the remaining letters are appended in order, which is exactly what slicing the remainder does.


STEP-BY-STEP THINKING

1. Create i and j at 0.
2. Loop while i < len(word1) and j < len(word2) and append both letters.
3. Move both pointers.
4. Append word1[i:] and word2[j:] (only one is non-empty).
5. Join the list into the answer.


DRY RUN — DETAILED WALKTHROUGH

word1 = "abcd", word2 = "pq"
i=0, j=0: append a, p -> i=1, j=1
i=1, j=1: append b, q -> i=2, j=2
j == len(word2) -> stop the loop
append word1[2:] = "cd" and word2[2:] = ""
result = "apbqcd"


EDGE CASES TO TEST

- Equal lengths.
- word1 longer than word2 and the reverse.
- Length 1 strings.
- Make sure the result starts with word1's letter.


COMMON INTERVIEW MISTAKES

1. Starting with word2.
2. Forgetting to append the remainder of the longer string.
3. Indexing past the end of the shorter string.
4. Building the answer with += in a long loop (use a list and join).


REUSABLE PATTERN TEMPLATE

i = j = 0
result = []
while i < len(a) and j < len(b):
    result.append(a[i]); result.append(b[j])
    i += 1; j += 1
result.append(a[i:]); result.append(b[j:])
return "".join(result)


COMPLEXITY ANALYSIS

All three methods are O(n + m) time and O(n + m) space because the answer has n + m characters. Building the result with a list and join avoids O(n^2) string concatenation.


INTERVIEW EXPLANATION — SAY THIS OUT LOUD

"I use one pointer per string. While both strings have letters I append one from each, always starting with word1. When one runs out, I append the remainder of the other. Each letter is visited once, so it is O(n + m)."


PATTERN MEMORY

Merge two sequences: one pointer per sequence, advance together while both last, then append the leftover.


REVISION CHECKLIST

[ ] Start with word1.
[ ] Append the leftover slice.
[ ] Use a list and join.
[ ] Handle unequal lengths both ways.
[ ] State O(n + m).


INTERVIEW SOLUTION SELECTION

INTERVIEW BEST SOLUTION: Two pointers with a while loop and a final remainder append. It is explicit, fast and general.

ADDITIONAL IMPLEMENTATION: The index-loop version and zip_longest version are included as equivalent alternatives.

"""

import random
from collections import Counter
from bisect import bisect_left, bisect_right


from itertools import zip_longest


def merge_alternately(word1: str, word2: str) -> str:
    i = j = 0
    result = []
    while i < len(word1) and j < len(word2):
        result.append(word1[i])
        result.append(word2[j])
        i += 1
        j += 1
    result.append(word1[i:])
    result.append(word2[j:])
    return "".join(result)


class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        return merge_alternately(word1, word2)


def run_tests() -> None:
    assert merge_alternately("abc", "pqr") == "apbqcr"
    assert merge_alternately("ab", "pqrs") == "apbqrs"
    assert merge_alternately("abcd", "pq") == "apbqcd"
    assert merge_alternately("a", "b") == "ab"
    assert merge_alternately("a", "bcdef") == "abcdef"
    print("All Merge Strings Alternately test cases passed.")


# ADDITIONAL APPROACH IMPLEMENTATIONS
def merge_alternately_index_loop(word1: str, word2: str) -> str:
    """One index that runs to the longer length."""
    result = []
    for k in range(max(len(word1), len(word2))):
        if k < len(word1):
            result.append(word1[k])
        if k < len(word2):
            result.append(word2[k])
    return "".join(result)


def merge_alternately_zip_longest(word1: str, word2: str) -> str:
    """Pythonic version with zip_longest."""
    return "".join(a + b for a, b in zip_longest(word1, word2, fillvalue=""))


def run_additional_tests() -> None:
    rng = random.Random(4)
    for _ in range(300):
        a = "".join(rng.choice("abc") for _ in range(rng.randint(1, 8)))
        b = "".join(rng.choice("xyz") for _ in range(rng.randint(1, 8)))
        expected = merge_alternately(a, b)
        assert expected == merge_alternately_index_loop(a, b) == merge_alternately_zip_longest(a, b)
        assert len(expected) == len(a) + len(b) and expected[0] == a[0]
    print("Index loop, zip_longest and two-pointer Merge Strings Alternately approaches passed (300 random tests).")


if __name__ == "__main__":
    run_tests()
    run_additional_tests()
