"""
844. BACKSPACE STRING COMPARE
LeetCode: https://leetcode.com/problems/backspace-string-compare/
Difficulty: Easy

PROBLEM
Given two strings s and t, return true if they are equal when both are typed into empty text editors. The character '#' means a backspace. Backspacing an empty text keeps the text empty.

Example 1: s = "ab#c", t = "ad#c" -> true (both become "ac")
Example 2: s = "ab##", t = "c#d#" -> true (both become "")
Example 3: s = "a#c", t = "b" -> false
Constraints: 1 <= s.length, t.length <= 200, lowercase letters and '#'.
Follow-up: can you solve it in O(n) time and O(1) space?

PATTERN
Two Pointers from the END of both strings (skip deleted characters)

APPROACH 1 — REPEATED SIMULATION
Find the first '#', delete it together with the character before it (if any), and repeat until no '#' remains.
Time O(n^2), space O(n).

APPROACH 2 — BUILD THE FINAL STRINGS WITH A STACK
Push letters; on '#', pop if the stack is not empty. Compare the two final stacks.
Time O(n + m), space O(n + m).

APPROACH 3 — TWO POINTERS FROM THE END (OPTIMAL)
A backspace only affects characters before it, so scan both strings from the right. Count pending backspaces; skip characters that are deleted; compare the next real characters of the two strings.
Time O(n + m), space O(1).

DRY RUN
s="ab#c", t="ad#c": from the right: c vs c equal. Next, s has # (skip b) -> a; t has # (skip d) -> a. a == a. Both exhausted -> true.

EDGE CASES
- More backspaces than characters: 'a##c' equals '#a#c' ('c').
- Only '#' characters: both become empty.
- One string becomes empty and the other does not.
- Backspaces at the start have no effect.

COMPLEXITY
Two pointers from the end: O(n + m) time and O(1) space. Stack: O(n + m) time and space.

INTERVIEW EXPLANATION
"Backspaces only erase characters to their left, so I process both strings from the end. For each string I keep a counter of pending backspaces and skip characters until I find the next character that survives. Then I compare the two surviving characters. If any pair differs the strings differ; if both pointers run out together they are equal. This is O(n + m) time and O(1) space."

COMMON MISTAKES
- Scanning from the left, where you cannot know which characters will be deleted.
- Comparing the strings after removing only the '#' characters.
- Forgetting that a backspace on empty text does nothing.


DETAILED STUDY NOTES — READ THIS BEFORE CODING

CORE IDEA

Reading from the right means that when we meet a backspace we already know it will delete the next surviving letters to its left. Counting pending backspaces is enough, so no stack is needed.


APPROACH ANALYSIS

APPROACH 1 — REPEATED SIMULATION
Find the first '#', delete it together with the character before it (if any), and repeat until no '#' remains.
Time O(n^2), space O(n).
Trade-off: Direct simulation of the editor. Slow but a good brute force to test the others.

APPROACH 2 — BUILD THE FINAL STRINGS WITH A STACK
Push letters; on '#', pop if the stack is not empty. Compare the two final stacks.
Time O(n + m), space O(n + m).
Trade-off: Clear and fast, but it uses extra memory, so it does not meet the follow-up.

APPROACH 3 — TWO POINTERS FROM THE END (OPTIMAL)
A backspace only affects characters before it, so scan both strings from the right. Count pending backspaces; skip characters that are deleted; compare the next real characters of the two strings.
Time O(n + m), space O(1).
Trade-off: Answers the follow-up. The only difficult part is writing the skip logic carefully.


WHY THE RECOMMENDED APPROACH WORKS

Process a string from the end. A '#' increases the skip counter, and each normal character either is skipped (counter > 0, counter decreases) or is the next surviving character. The surviving characters, read from the end, are exactly the characters of the final text in reverse. Comparing the two final texts character by character in reverse order is equivalent to comparing them in order.


STEP-BY-STEP THINKING

1. Realize that a backspace deletes the nearest surviving character before it.
2. Scan both strings from right to left.
3. Write a helper next_valid(string, index) that returns the index of the next surviving character (or -1).
4. Compare the characters found by the helper in both strings.
5. If one is exhausted and the other is not, return false.
6. Verify against the stack solution with random tests.


DRY RUN — DETAILED WALKTHROUGH

s = "a##c", t = "#a#c"
s from the right: c is a normal character with no pending backspaces -> surviving char 'c' at index 3
t from the right: c -> surviving char 'c' at index 3
Compare c == c. Move both left.
s: '#' skip=1, '#' skip=2, 'a' skip=1 (deleted) -> index runs out -> -1
t: '#' skip=1, 'a' skip=0 (deleted), '#' skip=1 -> index runs out -> -1
Both are -1 -> equal -> true


EDGE CASES TO TEST

- More backspaces than characters: 'a##c' equals '#a#c' ('c').
- Only '#' characters: both become empty.
- One string becomes empty and the other does not.
- Backspaces at the start have no effect.
- Different lengths but equal final text.


COMMON INTERVIEW MISTAKES

1. Scanning from the left, where you cannot know which characters will be deleted.
2. Comparing the strings after removing only the '#' characters.
3. Forgetting that a backspace on empty text does nothing.
4. Returning True when only one pointer is exhausted.


REUSABLE PATTERN TEMPLATE

def next_valid(string, i):
    skip = 0
    while i >= 0:
        if string[i] == '#':
            skip += 1
        elif skip:
            skip -= 1
        else:
            return i
        i -= 1
    return -1


COMPLEXITY ANALYSIS

Simulation O(n^2). Stack O(n + m) time and space. Two pointers: each index is visited at most once by a pointer, so O(n + m) time and O(1) extra space because only counters and indices are kept.


INTERVIEW EXPLANATION — SAY THIS OUT LOUD

"Backspaces only erase characters to their left, so I process both strings from the end. For each string I keep a counter of pending backspaces and skip characters until I find the next character that survives. Then I compare the two surviving characters. If any pair differs the strings differ; if both pointers run out together they are equal. This is O(n + m) time and O(1) space."


PATTERN MEMORY

Backspace / undo problems: read from the end and count pending deletions. It turns a stack into two integers.


REVISION CHECKLIST

[ ] Scan from the right.
[ ] Skip counter per string.
[ ] Compare only surviving characters.
[ ] Handle exhausted strings correctly.
[ ] State O(1) space for the follow-up.


INTERVIEW SOLUTION SELECTION

INTERVIEW BEST SOLUTION: Two pointers from the end with skip counters (O(1) space). The stack solution is the simple first answer.

ADDITIONAL IMPLEMENTATION: The repeated simulation and the stack solution are implemented and checked against the two pointer solution on random strings.

"""

import random
from collections import Counter
from bisect import bisect_left, bisect_right


def backspace_compare(s: str, t: str) -> bool:
    def next_valid(string: str, i: int) -> int:
        skip = 0
        while i >= 0:
            if string[i] == "#":
                skip += 1
            elif skip:
                skip -= 1
            else:
                return i
            i -= 1
        return -1

    i, j = len(s) - 1, len(t) - 1
    while True:
        i, j = next_valid(s, i), next_valid(t, j)
        if i < 0 or j < 0:
            return i < 0 and j < 0
        if s[i] != t[j]:
            return False
        i -= 1
        j -= 1


class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        return backspace_compare(s, t)


def run_tests() -> None:
    assert backspace_compare("ab#c", "ad#c") is True
    assert backspace_compare("ab##", "c#d#") is True
    assert backspace_compare("a#c", "b") is False
    assert backspace_compare("a##c", "#a#c") is True
    assert backspace_compare("y#fo##f", "y#f#o##f") is True
    assert backspace_compare("###", "") is True
    assert backspace_compare("a", "ab#") is True            # "ab#" becomes "a"
    assert backspace_compare("a", "ab") is False
    print("All Backspace String Compare test cases passed.")


# ADDITIONAL APPROACH IMPLEMENTATIONS
def final_text_stack(string: str) -> str:
    """O(n) time and O(n) space: simulate the editor with a stack."""
    stack = []
    for ch in string:
        if ch == "#":
            if stack:
                stack.pop()
        else:
            stack.append(ch)
    return "".join(stack)


def backspace_compare_stack(s: str, t: str) -> bool:
    return final_text_stack(s) == final_text_stack(t)


def final_text_simulation(string: str) -> str:
    """O(n^2) time: repeatedly delete the first '#' and the character before it."""
    chars = list(string)
    while "#" in chars:
        k = chars.index("#")
        del chars[k]
        if k > 0:
            del chars[k - 1]
    return "".join(chars)


def run_additional_tests() -> None:
    rng = random.Random(9)
    for _ in range(500):
        s = "".join(rng.choice("ab#") for _ in range(rng.randint(1, 10)))
        t = "".join(rng.choice("ab#") for _ in range(rng.randint(1, 10)))
        expected = final_text_simulation(s) == final_text_simulation(t)
        assert backspace_compare_stack(s, t) == expected
        assert backspace_compare(s, t) == expected
    print("Simulation, stack and two-pointer Backspace String Compare approaches passed (500 random tests).")


if __name__ == "__main__":
    run_tests()
    run_additional_tests()
