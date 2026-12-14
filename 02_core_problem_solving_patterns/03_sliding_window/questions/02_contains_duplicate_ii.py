"""
02. CONTAINS DUPLICATE II
========================
LeetCode: 219
Difficulty: Easy
Pattern: Fixed-size Sliding Window + Hash Set

PROBLEM
-------
Given an integer array `nums` and an integer `k`, return True if there are
 two different indices i and j such that:

    nums[i] == nums[j]  and  abs(i - j) <= k

Otherwise, return False.

EXAMPLE
-------
nums = [1, 2, 3, 1], k = 3
Output: True
Explanation: nums[0] and nums[3] are both 1, and their index distance is 3.

nums = [1, 0, 1, 1], k = 1
Output: True
Explanation: The two 1s at indices 2 and 3 are only one position apart.

nums = [1, 2, 3, 1, 2, 3], k = 2
Output: False
Explanation: Equal values exist, but no equal pair is within distance 2.

KEY OBSERVATION
---------------
While checking the current element nums[right], we only need to remember the
previous k elements. Any equal value outside those k positions is too far away
and cannot form a valid pair with the current element.

APPROACH 1: BRUTE FORCE
----------------------
For every index i, inspect the next at most k positions. If any value matches,
return True.

Time:  O(n * k) in the worst case
Space: O(1) auxiliary space

APPROACH 2: SLIDING WINDOW + SET (OPTIMAL)
-----------------------------------------
Maintain a set containing values from the previous window of at most k items.

For each index right:
1. Check whether nums[right] is already in the set.
2. If yes, a duplicate is within distance k, so return True.
3. Otherwise, add nums[right].
4. If the set now represents more than k previous/current positions, remove
   nums[right - k]. This makes room for the next iteration.

The membership check and set insertion/removal take O(1) average time.

Time:  O(n) average
Space: O(min(n, k + 1))

IMPORTANT EDGE CASES
-------------------
- k = 0: no two different indices can have distance 0, so return False.
- k >= len(nums): any repeated value is close enough by index distance.
- An array with no repeated values returns False.

Run this file directly to execute the included tests.
"""

from typing import List


def contains_nearby_duplicate_brute(nums: List[int], k: int) -> bool:
    """Brute-force solution: O(n*k) time and O(1) extra space."""
    if k <= 0:
        return False

    n = len(nums)
    for i in range(n):
        # Only inspect positions that can be at distance <= k from i.
        last = min(n, i + k + 1)
        for j in range(i + 1, last):
            if nums[i] == nums[j]:
                return True
    return False


def contains_nearby_duplicate(nums: List[int], k: int) -> bool:
    """Optimal sliding-window solution: O(n) average time."""
    if k <= 0:
        return False

    window = set()

    for right, value in enumerate(nums):
        # The set contains values from the previous at-most-k positions.
        if value in window:
            return True

        window.add(value)

        # Keep only the most recent k positions for the next iteration.
        if len(window) > k:
            window.remove(nums[right - k])

    return False


class Solution:
    """LeetCode-compatible solution class."""

    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        return contains_nearby_duplicate(nums, k)


def run_tests() -> None:
    test_cases = [
        ([1, 2, 3, 1], 3, True),
        ([1, 0, 1, 1], 1, True),
        ([1, 2, 3, 1, 2, 3], 2, False),
        ([1, 2, 3], 0, False),
        ([1, 1], 1, True),
        ([], 5, False),
        ([5, 6, 7, 5], 2, False),
    ]

    for nums, k, expected in test_cases:
        actual = contains_nearby_duplicate(nums, k)
        assert actual is expected, (
            f"nums={nums}, k={k}: expected {expected}, got {actual}"
        )
        # Confirm the brute-force and optimized implementations agree.
        assert contains_nearby_duplicate_brute(nums, k) is expected

    print("All Contains Duplicate II tests passed.")


if __name__ == "__main__":
    run_tests()
