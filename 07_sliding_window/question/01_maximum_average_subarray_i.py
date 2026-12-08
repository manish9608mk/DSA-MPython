"""
643. MAXIMUM AVERAGE SUBARRAY I
LeetCode: https://leetcode.com/problems/maximum-average-subarray-i/
Difficulty: Easy

PROBLEM

You are given an integer array nums consisting of n elements and an integer k.
Find a contiguous subarray of length exactly k that has the maximum average
value, and return this value. Your answer is accepted if the error is within
10^-5 of the correct answer.

Example 1:
    nums = [1, 12, -5, -6, 50, 3], k = 4
    Output: 12.75
    Explanation:
        [1, 12, -5, -6] -> sum 2, average 0.5
        [12, -5, -6, 50] -> sum 51, average 12.75
        [-5, -6, 50, 3] -> sum 42, average 10.5

Example 2:
    nums = [5], k = 1
    Output: 5.0

Constraints:
    1 <= k <= n <= 10^5
    -10^4 <= nums[i] <= 10^4

PATTERN

Fixed Size Sliding Window.

IMPORTANT OBSERVATION

Every candidate window has exactly k elements:

    average = window_sum / k

Because k is constant and positive, maximizing the average is exactly the
same as maximizing the window sum. Find the maximum window sum first, then
divide it by k once at the end.


APPROACH 1 — BRUTE FORCE: RECALCULATE EVERY WINDOW

For every valid starting index, calculate the sum of the next k elements
from scratch. Keep the largest sum.

Time:  O((n - k + 1) * k) = O(n * k)
Space: O(1) auxiliary space.

Trade-off: Easy to understand, but the same elements are added repeatedly.
It can be too slow when both n and k are large.


APPROACH 2 — PREFIX SUM

Build prefix where:

    prefix[i] = sum of nums[0:i]

Use a leading zero so the sum of nums[left:right + 1] is:

    prefix[right + 1] - prefix[left]

For a window starting at start and having length k:

    window_sum = prefix[start + k] - prefix[start]

Time:  O(n) to build the prefix array and inspect all windows.
Space: O(n) for the prefix array.

Trade-off: Each window sum is obtained in O(1), but we store an additional
array. For a fixed-size window, we can do the same work without that array.


APPROACH 3 — FIXED SIZE SLIDING WINDOW (OPTIMAL)

1. Calculate the sum of the first k elements once.
2. Treat it as the current window sum and the initial maximum.
3. Move the window one position to the right:
       new_sum = old_sum + incoming_element - outgoing_element
4. Update the maximum sum after every move.
5. Return max_sum / k.

The incoming element is nums[right]. The outgoing element is nums[right - k].

Time:  O(n). The first window costs O(k), then each of the remaining windows
       is updated in O(1). Since k <= n, total time is O(n).
Space: O(1) auxiliary space.

This is the recommended interview solution.


WHY SLIDING WINDOW WORKS

Consecutive windows overlap in k - 1 elements. When the window moves right,
only two things change: one new element enters and one old element leaves.
There is no need to add all k elements again.

The invariant is: before each maximum update, window_sum equals the sum of
the current contiguous window of exactly k elements. We establish it with
the first window. Every slide preserves it by adding the entering value and
subtracting the leaving value. Therefore max_sum always stores the largest
sum among all windows seen so far.


DETAILED DRY RUN

nums = [1, 12, -5, -6, 50, 3], k = 4

Initial window:
    [1, 12, -5, -6]
    window_sum = 1 + 12 - 5 - 6 = 2
    max_sum = 2

Slide 1:
    Incoming = 50
    Outgoing = 1
    new_sum = 2 + 50 - 1 = 51
    Current window = [12, -5, -6, 50]
    max_sum = max(2, 51) = 51

Slide 2:
    Incoming = 3
    Outgoing = 12
    new_sum = 51 + 3 - 12 = 42
    Current window = [-5, -6, 50, 3]
    max_sum = max(51, 42) = 51

Final answer = 51 / 4 = 12.75


STEP-BY-STEP INTERVIEW THINKING

1. The words "contiguous subarray" indicate that elements must be next to
   each other.
2. The window length is exactly k, so this is a fixed-size window.
3. Since every candidate has the same length, maximize the sum instead of
   calculating every average separately.
4. Calculate the first window once.
5. For every next window, add the incoming element and remove the outgoing
   element: nums[right] - nums[right - k].
6. Keep the maximum sum and divide by k at the end.


EDGE CASES TO TEST

- k = 1: every individual element is a candidate.
- k = n: there is only one possible window.
- All values are negative: initialize max_sum from the first window, NOT 0.
- Repeated values: all windows may have the same sum.
- Mixed positive and negative values.


COMMON MISTAKES

1. Initializing max_sum = 0. This fails when every window sum is negative.
2. Removing nums[right - k + 1]. The outgoing index is right - k.
3. Starting the sliding loop at 0 or k - 1. The first k elements are already
   included, so right starts at k.
4. Recalculating sum(nums[left:left + k]) inside the loop. That loses the
   O(n) sliding-window advantage.
5. Forgetting to divide the maximum sum by k before returning.


REUSABLE FIXED-SIZE WINDOW TEMPLATE

window_sum = sum(nums[:k])
answer = window_sum

for right in range(k, len(nums)):
    window_sum += nums[right] - nums[right - k]
    answer = max(answer, window_sum)


COMPLEXITY COMPARISON

Brute force:   O(n * k) time, O(1) auxiliary space.
Prefix sum:   O(n) time,     O(n) auxiliary space.
Sliding window: O(n) time,   O(1) auxiliary space.


INTERVIEW EXPLANATION — SAY THIS OUT LOUD

"The brute-force approach recalculates every window sum and takes O(n*k)
time. Since all windows have the same length k, maximizing the average is
equivalent to maximizing the sum. I calculate the first window once, then
slide it by adding the incoming element and subtracting the outgoing element.
I update the maximum sum after each slide and divide by k at the end. Every
element is processed a constant number of times, so the time complexity is
O(n), with O(1) auxiliary space."


REVISION CHECKLIST

[ ] Explain why maximizing the sum maximizes the average.
[ ] Write the brute-force solution and state O(n*k).
[ ] Explain the prefix-sum range formula.
[ ] Remember incoming index = right and outgoing index = right - k.
[ ] Initialize max_sum using the first window (works with negative values).
[ ] State O(n) time and O(1) auxiliary space for sliding window.

"""

from __future__ import annotations

import math
import random
from typing import List


def find_max_average_brute(nums: List[int], k: int) -> float:
    """Approach 1: recalculate each length-k window. O(n*k) time, O(1) space."""
    max_sum = float("-inf")

    for start in range(len(nums) - k + 1):
        window_sum = 0
        for i in range(start, start + k):
            window_sum += nums[i]
        max_sum = max(max_sum, window_sum)

    return max_sum / k


def find_max_average_prefix(nums: List[int], k: int) -> float:
    """Approach 2: prefix sums. O(n) time and O(n) auxiliary space."""
    n = len(nums)
    prefix = [0] * (n + 1)

    for i, value in enumerate(nums):
        prefix[i + 1] = prefix[i] + value

    max_sum = float("-inf")
    for start in range(n - k + 1):
        window_sum = prefix[start + k] - prefix[start]
        max_sum = max(max_sum, window_sum)

    return max_sum / k


def find_max_average_sliding_window(nums: List[int], k: int) -> float:
    """Approach 3: optimal fixed-size sliding window. O(n) time, O(1) space."""
    window_sum = sum(nums[:k])
    max_sum = window_sum

    for right in range(k, len(nums)):
        window_sum += nums[right] - nums[right - k]
        max_sum = max(max_sum, window_sum)

    return max_sum / k


class Solution:
    """LeetCode submission class."""

    def findMaxAverage(self, nums: List[int], k: int) -> float:
        return find_max_average_sliding_window(nums, k)


def run_tests() -> None:
    """Deterministic examples and important edge cases."""
    test_cases = [
        ([1, 12, -5, -6, 50, 3], 4, 12.75),
        ([5], 1, 5.0),
        ([1, 2, 3, 4, 5], 2, 4.5),
        ([-1, -2, -3, -4], 2, -1.5),
        ([5, 5, 5, 5], 2, 5.0),
        ([1, 2, 3], 3, 2.0),
        ([-10, -5, -2], 1, -2.0),
        ([0, 0, 0, 0], 3, 0.0),
    ]

    solution = Solution()
    for nums, k, expected in test_cases:
        actual = solution.findMaxAverage(nums, k)
        assert math.isclose(actual, expected, rel_tol=1e-9, abs_tol=1e-9), (
            f"Failed: nums={nums}, k={k}, expected={expected}, actual={actual}"
        )

    print("All Maximum Average Subarray I test cases passed.")


def run_additional_tests() -> None:
    """Cross-check all approaches on hundreds of random valid inputs."""
    rng = random.Random(643)

    for _ in range(500):
        n = rng.randint(1, 15)
        nums = [rng.randint(-100, 100) for _ in range(n)]
        k = rng.randint(1, n)

        brute = find_max_average_brute(nums, k)
        prefix = find_max_average_prefix(nums, k)
        sliding = find_max_average_sliding_window(nums, k)

        assert math.isclose(brute, prefix, rel_tol=1e-9, abs_tol=1e-9)
        assert math.isclose(brute, sliding, rel_tol=1e-9, abs_tol=1e-9)

    print("All 3 approaches passed 500 randomized cross-checks.")


if __name__ == "__main__":
    run_tests()
    run_additional_tests()
