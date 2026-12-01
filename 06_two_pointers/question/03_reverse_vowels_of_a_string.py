"""
345. REVERSE VOWELS OF A STRING
LeetCode: https://leetcode.com/problems/reverse-vowels-of-a-string/
Difficulty: Easy

PROBLEM
Given a string s, reverse only the vowels of the string and return it. The vowels are a, e, i, o, u in lower and upper case, and they may appear more than once. All other characters stay in their original positions.

Example 1: s = "hello" -> "holle"
Example 2: s = "leetcode" -> "leotcede"
Constraints: 1 <= s.length <= 3*10^5, s consists of printable ASCII characters.

PATTERN
Two Pointers (opposite ends) + in-place swap on a character list

APPROACH 1 — COLLECT, REVERSE, REFILL
Scan s and collect all vowels in a list. Walk through s again; every time you see a vowel, take the next vowel from the END of the collected list.
Time O(n), space O(n).

APPROACH 2 — TWO POINTERS (OPTIMAL)
Convert the string to a list (strings are immutable). Move left forward until it sits on a vowel and right backward until it sits on a vowel, swap them, and continue until the pointers meet.
Time O(n), space O(n) for the list (O(1) extra).

DRY RUN
"hello": left skips h and stops on e (index 1); right is already on o (index 4). Swap e and o -> "holle". The pointers then cross, so we stop.

EDGE CASES
- No vowels: 'bcd' stays the same.
- Only vowels: 'aeiou' -> 'uoiea'.
- Mixed case: 'aA' -> 'Aa' (case is kept with the letter).
- Single character or empty string.

COMPLEXITY
O(n) time. A character list is needed because Python strings are immutable, so the space is O(n) for the list.

INTERVIEW EXPLANATION
"I move a left pointer forward to the next vowel and a right pointer backward to the previous vowel, swap them, and continue until the pointers meet. I convert the string to a list first because strings are immutable. It is O(n) time."

COMMON MISTAKES
- Trying to assign to s[i] directly (strings are immutable).
- Forgetting uppercase vowels.
- Not checking left < right inside the inner while loops, which can run past the other pointer.


DETAILED STUDY NOTES — READ THIS BEFORE CODING

CORE IDEA

Only the vowel positions matter. Two pointers walking inward skip consonants and pair the first remaining vowel from the left with the first remaining vowel from the right.


APPROACH ANALYSIS

APPROACH 1 — COLLECT, REVERSE, REFILL
Scan s and collect all vowels in a list. Walk through s again; every time you see a vowel, take the next vowel from the END of the collected list.
Time O(n), space O(n).
Trade-off: Easy to reason about, but uses an extra list and two passes.

APPROACH 2 — TWO POINTERS (OPTIMAL)
Convert the string to a list (strings are immutable). Move left forward until it sits on a vowel and right backward until it sits on a vowel, swap them, and continue until the pointers meet.
Time O(n), space O(n) for the list (O(1) extra).
Trade-off: One pass and the standard two pointer pattern; most interviewers expect this.


WHY THE RECOMMENDED APPROACH WORKS

After each swap the vowels at positions left and right are in their final places, and all vowels between them are untouched. The k-th vowel from the left must receive the k-th vowel from the right, and walking inward pairs exactly those. Consonants are never moved, so their positions are preserved.


STEP-BY-STEP THINKING

1. Define the vowel set including uppercase.
2. Convert the string into a list.
3. Move left to the next vowel, staying below right.
4. Move right to the previous vowel, staying above left.
5. Swap and move both pointers.
6. Join the list into a string.


DRY RUN — DETAILED WALKTHROUGH

s = "leetcode" -> chars = [l,e,e,t,c,o,d,e]
left=0 (l is not a vowel) -> left=1 (e, vowel)
right=7 (e, vowel). Swap chars[1] and chars[7] -> [l,e,e,t,c,o,d,e] (both are e)
left=2, right=6 (d not a vowel) -> right=5 (o, vowel). left=2 is e. Swap -> [l,e,o,t,c,e,d,e]
left=3 (t is not a vowel) -> left=4, which equals right, so the inner loops stop. Swapping a position with itself changes nothing.
left=5, right=3 -> pointers crossed. Stop.
result = "leotcede"


EDGE CASES TO TEST

- No vowels: 'bcd' stays the same.
- Only vowels: 'aeiou' -> 'uoiea'.
- Mixed case: 'aA' -> 'Aa' (case is kept with the letter).
- Single character or empty string.
- Vowels at both ends or adjacent.


COMMON INTERVIEW MISTAKES

1. Trying to assign to s[i] directly (strings are immutable).
2. Forgetting uppercase vowels.
3. Not checking left < right inside the inner while loops, which can run past the other pointer.
4. Swapping when only one pointer is on a vowel.


REUSABLE PATTERN TEMPLATE

chars = list(s)
left, right = 0, len(chars) - 1
while left < right:
    while left < right and chars[left] not in vowels:
        left += 1
    while left < right and chars[right] not in vowels:
        right -= 1
    chars[left], chars[right] = chars[right], chars[left]
    left += 1
    right -= 1


COMPLEXITY ANALYSIS

Both solutions are O(n) time. The collect-and-refill method uses an additional list of vowels (O(v)) plus the output; the two pointer method modifies a single character list, so it needs only O(1) additional space beyond the list that Python requires for a mutable copy.


INTERVIEW EXPLANATION — SAY THIS OUT LOUD

"I move a left pointer forward to the next vowel and a right pointer backward to the previous vowel, swap them, and continue until the pointers meet. I convert the string to a list first because strings are immutable. It is O(n) time."


PATTERN MEMORY

Reverse only selected characters: skip the rest with while loops and swap the selected ones with left and right pointers. Always bound the inner loops with left < right.


REVISION CHECKLIST

[ ] Use a set for vowels, uppercase included.
[ ] Convert the string to a list.
[ ] Guard inner loops with left < right.
[ ] Swap, then move both pointers.
[ ] Explain why strings need a list.


INTERVIEW SOLUTION SELECTION

INTERVIEW BEST SOLUTION: Two pointers with swaps on a character list. One pass, simple and expected in interviews.

ADDITIONAL IMPLEMENTATION: The collect-and-refill approach is shown as a readable alternative and as a cross-check.

"""

import random
from collections import Counter
from bisect import bisect_left, bisect_right


VOWELS = set("aeiouAEIOU")


def reverse_vowels(s: str) -> str:
    chars = list(s)
    left, right = 0, len(chars) - 1
    while left < right:
        while left < right and chars[left] not in VOWELS:
            left += 1
        while left < right and chars[right] not in VOWELS:
            right -= 1
        chars[left], chars[right] = chars[right], chars[left]
        left += 1
        right -= 1
    return "".join(chars)


class Solution:
    def reverseVowels(self, s: str) -> str:
        return reverse_vowels(s)


def run_tests() -> None:
    assert reverse_vowels("hello") == "holle"
    assert reverse_vowels("leetcode") == "leotcede"
    assert reverse_vowels("aA") == "Aa"
    assert reverse_vowels("bcd") == "bcd"
    assert reverse_vowels("aeiou") == "uoiea"
    assert reverse_vowels("a") == "a"
    assert reverse_vowels("") == ""
    print("All Reverse Vowels of a String test cases passed.")


# ADDITIONAL APPROACH IMPLEMENTATIONS
def reverse_vowels_collect(s: str) -> str:
    """O(n) time and O(v) extra space: collect vowels, then refill from the end."""
    vowels = [ch for ch in s if ch in VOWELS]
    result = []
    for ch in s:
        result.append(vowels.pop() if ch in VOWELS else ch)
    return "".join(result)


def run_additional_tests() -> None:
    rng = random.Random(3)
    for _ in range(300):
        s = "".join(rng.choice("abcdeAEIOUxyz") for _ in range(rng.randint(0, 14)))
        assert reverse_vowels(s) == reverse_vowels_collect(s)
        assert reverse_vowels(reverse_vowels(s)) == s            # reversing twice gives the original
    print("Collect-and-refill and two-pointer Reverse Vowels approaches passed (300 random tests).")


if __name__ == "__main__":
    run_tests()
    run_additional_tests()
