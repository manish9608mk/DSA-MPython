"""
845. LONGEST MOUNTAIN IN ARRAY
LeetCode: https://leetcode.com/problems/longest-mountain-in-array/
Difficulty: Medium

PROBLEM
An array arr is a mountain if it has length at least 3 and there is an index i with 0 < i < arr.length - 1 such that arr[0] < arr[1] < ... < arr[i] > arr[i+1] > ... > arr[arr.length - 1]. Given an integer array arr, return the length of the longest subarray that is a mountain, or 0 if there is none.

Example 1: arr = [2,1,4,7,3,2,5] -> 5 ([1,4,7,3,2])
Example 2: arr = [2,2,2] -> 0
Constraints: 1 <= arr.length <= 10^4, 0 <= arr[i] <= 10^4. Follow-up: one pass and O(1) space.

PATTERN
Two Pointers (expand left and right from each peak) in one pass

APPROACH 1 — BRUTE FORCE
For every subarray of length at least 3, test whether it is a mountain by walking up and then down.
Time O(n^3), space O(1).

APPROACH 2 — UP AND DOWN ARRAYS
up[i] = number of strictly increasing steps ending at i; down[i] = number of strictly decreasing steps starting at i. A peak is any i with both greater than 0, and the mountain length is up[i] + down[i] + 1.
Time O(n), space O(n).

APPROACH 3 — EXPAND FROM EACH PEAK WITH TWO POINTERS (OPTIMAL)
Find an index i with arr[i-1] < arr[i] > arr[i+1]. Move left down while the values keep increasing toward the peak, move right up while they keep decreasing, record right - left + 1, and jump i to right (the next mountain starts at or after right).
Time O(n), space O(1).

DRY RUN
[2,1,4,7,3,2,5]: i=3 (7) is a peak (4<7>3). left goes 3->2->1 (1<4<7), right goes 3->4->5 (7>3>2) -> length 5-1+1 = 5. Jump i to 5; 2 < 5 is not a peak. Answer 5.

EDGE CASES
- Fewer than 3 elements: 0.
- Strictly increasing or strictly decreasing array: no peak, 0.
- Plateaus (equal neighbours) break mountains.
- Two mountains sharing no element, or touching at the valley.

COMPLEXITY
O(n) time because after expanding a mountain we jump i to its right end, so each element is scanned a constant number of times; O(1) space.

INTERVIEW EXPLANATION
"A mountain is built around a peak, so I look for indices that are strictly higher than both neighbours. For each peak I walk left while the values decrease and right while the values decrease, which gives the mountain length. Then I jump the scan index to the right end of that mountain, so every element is visited a constant number of times. This is O(n) time and O(1) space."

COMMON MISTAKES
- Treating equal neighbours as part of a slope: increases and decreases must be strict.
- Not jumping i after a mountain, which makes the solution O(n^2) on some inputs.
- Counting a mountain with only an upward or only a downward side.


DETAILED STUDY NOTES — READ THIS BEFORE CODING

CORE IDEA

Every mountain has exactly one peak, and from the peak the strictly increasing side to the left and strictly decreasing side to the right are determined. Therefore it is enough to expand around each peak once.


APPROACH ANALYSIS

APPROACH 1 — BRUTE FORCE
For every subarray of length at least 3, test whether it is a mountain by walking up and then down.
Time O(n^3), space O(1).
Trade-off: Obviously correct, too slow for n = 10^4.

APPROACH 2 — UP AND DOWN ARRAYS
up[i] = number of strictly increasing steps ending at i; down[i] = number of strictly decreasing steps starting at i. A peak is any i with both greater than 0, and the mountain length is up[i] + down[i] + 1.
Time O(n), space O(n).
Trade-off: Easy to prove, but uses two extra arrays.

APPROACH 3 — EXPAND FROM EACH PEAK WITH TWO POINTERS (OPTIMAL)
Find an index i with arr[i-1] < arr[i] > arr[i+1]. Move left down while the values keep increasing toward the peak, move right up while they keep decreasing, record right - left + 1, and jump i to right (the next mountain starts at or after right).
Time O(n), space O(1).
Trade-off: One pass with constant space; each element is visited a constant number of times.


WHY THE RECOMMENDED APPROACH WORKS

For a peak at i, the largest mountain around it extends left while arr[l-1] < arr[l] and right while arr[r] > arr[r+1], because any extension that breaks strictness would no longer be a mountain. Two different mountains cannot overlap in an interior element (they would share a peak), and a mountain's right end is either the end of the array or a valley/plateau, so the next peak is at least one step after right. Hence jumping i to right never skips a peak.


STEP-BY-STEP THINKING

1. Define a peak: strictly greater than both neighbours.
2. Loop i from 1 to n - 2 looking for peaks.
3. Expand left and right from the peak with while loops.
4. Record the length and update the answer.
5. Jump i to right to avoid rescanning.
6. Verify against the brute force.


DRY RUN — DETAILED WALKTHROUGH

arr = [2,1,4,7,3,2,5]
i=1: 2 < 1? no, not a peak -> i=2
i=2: 1 < 4 but 4 < 7, not a peak -> i=3
i=3: 4 < 7 > 3 -> peak.
     left starts at 2 (value 4). arr[1]=1 < arr[2]=4, so left=1. Then arr[0]=2 < arr[1]=1 is false, so left stops at 1.
     right starts at 4 (value 3). arr[4]=3 > arr[5]=2, so right=5. Then arr[5]=2 > arr[6]=5 is false, so right stops at 5.
     length = 5 - 1 + 1 = 5, jump i = 5
i=5: arr[4]=3 < 2? no -> i=6 stop
answer = 5


EDGE CASES TO TEST

- Fewer than 3 elements: 0.
- Strictly increasing or strictly decreasing array: no peak, 0.
- Plateaus (equal neighbours) break mountains.
- Two mountains sharing no element, or touching at the valley.
- The whole array is a mountain.


COMMON INTERVIEW MISTAKES

1. Treating equal neighbours as part of a slope: increases and decreases must be strict.
2. Not jumping i after a mountain, which makes the solution O(n^2) on some inputs.
3. Counting a mountain with only an upward or only a downward side.
4. Off-by-one in the length: right - left + 1.


REUSABLE PATTERN TEMPLATE

best, i = 0, 1
while i < len(arr) - 1:
    if arr[i - 1] < arr[i] > arr[i + 1]:
        left = i - 1
        while left > 0 and arr[left - 1] < arr[left]:
            left -= 1
        right = i + 1
        while right < len(arr) - 1 and arr[right] > arr[right + 1]:
            right += 1
        best = max(best, right - left + 1)
        i = right
    else:
        i += 1


COMPLEXITY ANALYSIS

Brute force O(n^3). Up and down arrays: two passes, O(n) time and O(n) space. Expand from peaks: O(n) time and O(1) space because i jumps to the end of each mountain.


INTERVIEW EXPLANATION — SAY THIS OUT LOUD

"A mountain is built around a peak, so I look for indices that are strictly higher than both neighbours. For each peak I walk left while the values decrease and right while the values decrease, which gives the mountain length. Then I jump the scan index to the right end of that mountain, so every element is visited a constant number of times. This is O(n) time and O(1) space."


PATTERN MEMORY

Longest shape (mountain, valley, zigzag) in an array: find the pivot, expand with two pointers, then jump past what you scanned so the total work stays O(n).


REVISION CHECKLIST

[ ] Strict inequalities.
[ ] Peak definition.
[ ] Jump i to right.
[ ] Length is right - left + 1.
[ ] Handle arrays shorter than 3.


INTERVIEW SOLUTION SELECTION

INTERVIEW BEST SOLUTION: Expand around each peak with two pointers and jump to the right end. It is O(n) time and O(1) space.

ADDITIONAL IMPLEMENTATION: The up/down arrays version and a brute force are implemented and compared on random arrays.

"""

import random
from collections import Counter
from bisect import bisect_left, bisect_right


def longest_mountain(arr: list[int]) -> int:
    best, i, n = 0, 1, len(arr)
    while i < n - 1:
        if arr[i - 1] < arr[i] > arr[i + 1]:
            left = i - 1
            while left > 0 and arr[left - 1] < arr[left]:
                left -= 1
            right = i + 1
            while right < n - 1 and arr[right] > arr[right + 1]:
                right += 1
            best = max(best, right - left + 1)
            i = right
        else:
            i += 1
    return best


class Solution:
    def longestMountain(self, arr: list[int]) -> int:
        return longest_mountain(arr)


def run_tests() -> None:
    assert longest_mountain([2, 1, 4, 7, 3, 2, 5]) == 5
    assert longest_mountain([2, 2, 2]) == 0
    assert longest_mountain([0, 1, 2, 3, 4, 5, 4, 3, 2, 1, 0]) == 11
    assert longest_mountain([2, 1]) == 0
    assert longest_mountain([1, 2, 3]) == 0
    assert longest_mountain([1, 3, 2]) == 3
    assert longest_mountain([9, 8, 7, 6, 5]) == 0
    assert longest_mountain([1, 3, 3, 2]) == 0
    print("All Longest Mountain in Array test cases passed.")


# ADDITIONAL APPROACH IMPLEMENTATIONS
def is_mountain(sub: list[int]) -> bool:
    k = 0
    while k + 1 < len(sub) and sub[k] < sub[k + 1]:
        k += 1
    if k == 0 or k == len(sub) - 1:
        return False
    while k + 1 < len(sub) and sub[k] > sub[k + 1]:
        k += 1
    return k == len(sub) - 1


def longest_mountain_brute_force(arr: list[int]) -> int:
    """O(n^3) time: test every subarray."""
    best = 0
    for i in range(len(arr)):
        for j in range(i + 2, len(arr)):
            if is_mountain(arr[i:j + 1]):
                best = max(best, j - i + 1)
    return best


def longest_mountain_up_down(arr: list[int]) -> int:
    """O(n) time and O(n) space: count strictly increasing and decreasing steps."""
    n = len(arr)
    up, down = [0] * n, [0] * n
    for i in range(1, n):
        if arr[i] > arr[i - 1]:
            up[i] = up[i - 1] + 1
    for i in range(n - 2, -1, -1):
        if arr[i] > arr[i + 1]:
            down[i] = down[i + 1] + 1
    return max((up[i] + down[i] + 1 for i in range(n) if up[i] and down[i]), default=0)


def run_additional_tests() -> None:
    rng = random.Random(16)
    for _ in range(400):
        arr = [rng.randint(0, 4) for _ in range(rng.randint(1, 11))]
        expected = longest_mountain_brute_force(arr)
        assert longest_mountain(arr) == expected
        assert longest_mountain_up_down(arr) == expected
    print("Brute force, up/down arrays and expand-from-peak Longest Mountain approaches passed (400 random tests).")


if __name__ == "__main__":
    run_tests()
    run_additional_tests()
