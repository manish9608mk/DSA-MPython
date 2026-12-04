"""
1877. MINIMIZE MAXIMUM PAIR SUM IN ARRAY
LeetCode: https://leetcode.com/problems/minimize-maximum-pair-sum-in-array/
Difficulty: Medium

PROBLEM
The pair sum of a pair (a, b) is a + b. The maximum pair sum is the largest pair sum in a list of pairs. Given an array nums of even length n, pair up the elements into n / 2 pairs such that each element is in exactly one pair and the maximum pair sum is minimized. Return the minimized maximum pair sum.

Example 1: nums = [3,5,2,3] -> 7 (pairs (3,3) and (5,2))
Example 2: nums = [3,5,4,2,4,6] -> 8 (pairs (3,5), (4,4), (6,2))
Constraints: n is even, 2 <= n <= 10^5, 1 <= nums[i] <= 10^5.

PATTERN
Greedy + Sorting + Two Pointers (smallest with largest)

APPROACH 1 — BRUTE FORCE (TRY EVERY PAIRING)
Pick the first element, try every possible partner, and recursively pair the rest. Take the pairing with the smallest maximum.
Time (n-1)!! (double factorial), space O(n).

APPROACH 2 — SORT + PAIR EXTREMES (OPTIMAL)
Sort the array and pair the i-th smallest with the i-th largest. The answer is the largest of these pair sums.
Time O(n log n), space O(1) extra (or O(n) for the sorted copy).

APPROACH 3 — COUNTING SORT + TWO POINTERS
Because values are at most 10^5, count the values, then use two pointers over the value range to form the pairs without a comparison sort.
Time O(n + max), space O(max).

DRY RUN
[3,5,4,2,4,6] sorted [2,3,4,4,5,6]: pairs (2,6)=8, (3,5)=8, (4,4)=8. Maximum is 8.

EDGE CASES
- Two elements: the answer is their sum.
- All equal values.
- A very large element pairs with the smallest.
- Many duplicates.

COMPLEXITY
O(n log n) because of the sort; the pairing step is O(n).

INTERVIEW EXPLANATION
"To keep the largest pair sum small, the biggest number must be paired with the smallest number, the second biggest with the second smallest, and so on. So I sort, pair the ends with two pointers, and take the maximum of those sums. It is O(n log n)."

COMMON MISTAKES
- Pairing neighbours (the two smallest, the next two...), which creates a huge pair at the end.
- Forgetting to sort first.
- Returning the sum of pair sums instead of the maximum.


DETAILED STUDY NOTES — READ THIS BEFORE CODING

CORE IDEA

The largest element will contribute to some pair sum no matter what. Giving it the smallest partner lowers that pair, and by induction the same holds for every remaining largest element.


APPROACH ANALYSIS

APPROACH 1 — BRUTE FORCE (TRY EVERY PAIRING)
Pick the first element, try every possible partner, and recursively pair the rest. Take the pairing with the smallest maximum.
Time (n-1)!! (double factorial), space O(n).
Trade-off: Only for tiny n. It is used here to prove the greedy rule.

APPROACH 2 — SORT + PAIR EXTREMES (OPTIMAL)
Sort the array and pair the i-th smallest with the i-th largest. The answer is the largest of these pair sums.
Time O(n log n), space O(1) extra (or O(n) for the sorted copy).
Trade-off: Short and provably optimal.

APPROACH 3 — COUNTING SORT + TWO POINTERS
Because values are at most 10^5, count the values, then use two pointers over the value range to form the pairs without a comparison sort.
Time O(n + max), space O(max).
Trade-off: Linear when max is small, but more code.


WHY THE RECOMMENDED APPROACH WORKS

Let L be the largest and S the smallest element. Suppose an optimal pairing has the pairs (L, X) and (S, Y). Rearrange them to (L, S) and (X, Y). The new sum L + S is at most L + X because S <= X. The new sum X + Y is at most L + X because Y <= L. So both new sums are at most L + X, which was already one of the old pair sums, and the maximum does not get worse. Therefore some optimal pairing pairs the largest with the smallest, and the same argument applies to the remaining elements, which gives the sorted extreme pairing.


STEP-BY-STEP THINKING

1. Think about the largest element: it always creates some pair sum.
2. To minimize that sum, pair it with the smallest element.
3. Repeat for the remaining elements, which is the same as pairing sorted ends.
4. Sort, then loop i from 0 to n/2 - 1 and compute nums[i] + nums[n - 1 - i].
5. Return the maximum.
6. Confirm with a brute force on small arrays.


DRY RUN — DETAILED WALKTHROUGH

nums = [3,5,2,3] -> sorted [2,3,3,5], n = 4
i=0: nums[0] + nums[3] = 2 + 5 = 7
i=1: nums[1] + nums[2] = 3 + 3 = 6
maximum pair sum = 7


EDGE CASES TO TEST

- Two elements: the answer is their sum.
- All equal values.
- A very large element pairs with the smallest.
- Many duplicates.
- n is always even.


COMMON INTERVIEW MISTAKES

1. Pairing neighbours (the two smallest, the next two...), which creates a huge pair at the end.
2. Forgetting to sort first.
3. Returning the sum of pair sums instead of the maximum.
4. Pairing an element with itself.


REUSABLE PATTERN TEMPLATE

nums.sort()
n = len(nums)
return max(nums[i] + nums[n - 1 - i] for i in range(n // 2))


COMPLEXITY ANALYSIS

Brute force explores (n-1)!! pairings. Sorting plus pairing is O(n log n) time. Counting sort with value-range pointers is O(n + max) time and O(max) space.


INTERVIEW EXPLANATION — SAY THIS OUT LOUD

"To keep the largest pair sum small, the biggest number must be paired with the smallest number, the second biggest with the second smallest, and so on. So I sort, pair the ends with two pointers, and take the maximum of those sums. It is O(n log n)."


PATTERN MEMORY

Minimize the maximum pair sum -> sort and pair smallest with largest. The same idea appears in Boats to Save People and Two City Scheduling.


REVISION CHECKLIST

[ ] Sort first.
[ ] Pair the extremes.
[ ] Take the maximum of the sums.
[ ] Explain the exchange argument.
[ ] Know the counting sort alternative.


INTERVIEW SOLUTION SELECTION

INTERVIEW BEST SOLUTION: Sort and pair the extremes with two pointers (or an index from the end). It is short and optimal.

ADDITIONAL IMPLEMENTATION: A brute force over all pairings and a counting sort version are included and compared on random arrays.

"""

import random
from collections import Counter
from bisect import bisect_left, bisect_right


from functools import lru_cache


def min_pair_sum(nums: list[int]) -> int:
    nums = sorted(nums)
    left, right = 0, len(nums) - 1
    best = 0
    while left < right:
        best = max(best, nums[left] + nums[right])
        left += 1
        right -= 1
    return best


class Solution:
    def minPairSum(self, nums: list[int]) -> int:
        return min_pair_sum(nums)


def run_tests() -> None:
    assert min_pair_sum([3, 5, 2, 3]) == 7
    assert min_pair_sum([3, 5, 4, 2, 4, 6]) == 8
    assert min_pair_sum([1, 1]) == 2
    assert min_pair_sum([1, 100]) == 101
    assert min_pair_sum([4, 4, 4, 4]) == 8
    print("All Minimize Maximum Pair Sum in Array test cases passed.")


# ADDITIONAL APPROACH IMPLEMENTATIONS
def min_pair_sum_brute_force(nums: list[int]) -> int:
    """Try every pairing (only for small n)."""
    @lru_cache(maxsize=None)
    def best(group: tuple) -> int:
        if not group:
            return 0
        first, rest = group[0], group[1:]
        answer = float("inf")
        for k in range(len(rest)):
            remaining = rest[:k] + rest[k + 1:]
            answer = min(answer, max(first + rest[k], best(remaining)))
        return answer

    return best(tuple(sorted(nums)))


def min_pair_sum_counting_sort(nums: list[int]) -> int:
    """O(n + max): counting sort, then pair the ends."""
    counts = [0] * (max(nums) + 1)
    for x in nums:
        counts[x] += 1
    ordered = [v for v in range(len(counts)) for _ in range(counts[v])]
    return max(ordered[i] + ordered[-1 - i] for i in range(len(ordered) // 2))


def run_additional_tests() -> None:
    rng = random.Random(12)
    for _ in range(300):
        nums = [rng.randint(1, 15) for _ in range(2 * rng.randint(1, 4))]
        exact = min_pair_sum_brute_force(nums)
        assert min_pair_sum(nums) == exact
        assert min_pair_sum_counting_sort(nums) == exact
    print("Brute force, counting sort and two-pointer Minimize Maximum Pair Sum approaches passed (300 random tests).")


if __name__ == "__main__":
    run_tests()
    run_additional_tests()
