"""
80. REMOVE DUPLICATES FROM SORTED ARRAY II
LeetCode: https://leetcode.com/problems/remove-duplicates-from-sorted-array-ii/
Difficulty: Medium

PROBLEM
Given an integer array nums sorted in non-decreasing order, remove some duplicates in place so that each unique element appears at most twice. The relative order of the elements must be kept. Return k, the number of elements after removing, with the result stored in the first k positions of nums. Use O(1) extra space.

Example 1: nums = [1,1,1,2,2,3] -> k = 5, nums = [1,1,2,2,3,_]
Example 2: nums = [0,0,1,1,1,1,2,3,3] -> k = 7, nums = [0,0,1,1,2,3,3,_,_]
Constraints: 1 <= n <= 3*10^4, -10^4 <= nums[i] <= 10^4, sorted.

PATTERN
Two Pointers (reader and writer) with a look-back of k positions

APPROACH 1 — COUNTER NEW LIST
Keep a Counter of how many times each value was already added to a new list and add a value only if its count is below 2.
Time O(n), space O(n).

APPROACH 2 — COUNT THE CURRENT RUN
Walk with a writer pointer and a count of the current run length. Write an element if it differs from the previous one (reset count to 1) or if the run count is still 2 or less.
Time O(n), space O(1).

APPROACH 3 — COMPARE WITH nums[write - 2] (OPTIMAL)
Write the current element when write < 2 or when it differs from nums[write - 2]. Because the array is sorted, if nums[write-2] equals the current value then there are already two copies in the kept part.
Time O(n), space O(1).

DRY RUN
[1,1,1,2,2,3]: write=0,1 take the first two 1s. Third 1 equals nums[write-2]=1, skip. 2 differs from nums[0]=1, write. 2 differs from nums[1]=1, write. 3 differs from nums[2]=2, write. k=5.

EDGE CASES
- Length 1 or 2: always kept entirely.
- All elements equal: [1,1,1,1] -> [1,1].
- No duplicates at all.
- Exactly two copies of everything.

COMPLEXITY
O(n) time, O(1) space for the comparison method. The pointers only move forward.

INTERVIEW EXPLANATION
"Because the array is sorted, equal values are adjacent. I keep a write pointer for the cleaned prefix. A new element is allowed if the prefix has fewer than two items or if it differs from the element two places behind the write pointer. If it equals nums[write-2], the prefix already has two copies of that value. This is O(n) time and O(1) space."

COMMON MISTAKES
- Comparing with nums[read - 2] instead of nums[write - 2]: the prefix is what matters, not the original array.
- Starting the comparison before write reaches 2.
- Counting duplicates globally instead of per run.


DETAILED STUDY NOTES — READ THIS BEFORE CODING

CORE IDEA

In a sorted array, at most k copies of a value remain in the cleaned prefix exactly when the value k positions behind the write position is different from the current value.


APPROACH ANALYSIS

APPROACH 1 — COUNTER NEW LIST
Keep a Counter of how many times each value was already added to a new list and add a value only if its count is below 2.
Time O(n), space O(n).
Trade-off: Easy but needs extra memory and ignores that the array is sorted.

APPROACH 2 — COUNT THE CURRENT RUN
Walk with a writer pointer and a count of the current run length. Write an element if it differs from the previous one (reset count to 1) or if the run count is still 2 or less.
Time O(n), space O(1).
Trade-off: Works but needs one more variable and careful updates.

APPROACH 3 — COMPARE WITH nums[write - 2] (OPTIMAL)
Write the current element when write < 2 or when it differs from nums[write - 2]. Because the array is sorted, if nums[write-2] equals the current value then there are already two copies in the kept part.
Time O(n), space O(1).
Trade-off: Shortest and generalizes to 'at most k duplicates' by replacing 2 with k.


WHY THE RECOMMENDED APPROACH WORKS

Invariant: nums[0:write] is sorted and contains each value at most twice. When we consider x, all copies of x in the prefix are at its end (sorted order). If nums[write-2] == x, then nums[write-2] and nums[write-1] are both x, so adding another x would create a third copy. If nums[write-2] != x then there are at most one copy of x in the prefix, so adding x keeps the property.


STEP-BY-STEP THINKING

1. Notice sortedness: duplicates are adjacent.
2. Define the invariant of the cleaned prefix.
3. Realize that checking one position back (nums[write-2]) is enough.
4. Allow the first two elements without any check.
5. Generalize to k copies by using write - k.
6. Test all-equal, no duplicates and exactly-two copies.


DRY RUN — DETAILED WALKTHROUGH

nums = [0,0,1,1,1,1,2,3,3], k = 2
write=0: take 0 (write<2) -> write=1
write=1: take 0 (write<2) -> write=2
x=1: nums[write-2]=nums[0]=0 != 1 -> take -> write=3
x=1: nums[1]=0 != 1 -> take -> write=4
x=1: nums[2]=1 == 1 -> skip
x=1: nums[2]=1 == 1 -> skip
x=2: nums[2]=1 != 2 -> take -> write=5
x=3: nums[3]=1 != 3 -> take -> write=6
x=3: nums[4]=2 != 3 -> take -> write=7
k = 7, nums[:7] = [0,0,1,1,2,3,3]


EDGE CASES TO TEST

- Length 1 or 2: always kept entirely.
- All elements equal: [1,1,1,1] -> [1,1].
- No duplicates at all.
- Exactly two copies of everything.
- Negative numbers.
- Generalize to k = 1 (Remove Duplicates I) or k = 3.


COMMON INTERVIEW MISTAKES

1. Comparing with nums[read - 2] instead of nums[write - 2]: the prefix is what matters, not the original array.
2. Starting the comparison before write reaches 2.
3. Counting duplicates globally instead of per run.
4. Forgetting that the return value is the new length.


REUSABLE PATTERN TEMPLATE

write = 0
for x in nums:
    if write < k or x != nums[write - k]:
        nums[write] = x
        write += 1
return write


COMPLEXITY ANALYSIS

Counter list: O(n) time and O(n) space. Run counting: O(n) time and O(1) space. Look-back comparison: O(n) time and O(1) space, with each element read once and written at most once.


INTERVIEW EXPLANATION — SAY THIS OUT LOUD

"Because the array is sorted, equal values are adjacent. I keep a write pointer for the cleaned prefix. A new element is allowed if the prefix has fewer than two items or if it differs from the element two places behind the write pointer. If it equals nums[write-2], the prefix already has two copies of that value. This is O(n) time and O(1) space."


PATTERN MEMORY

At most k copies in a sorted array: write x if write < k or x != nums[write - k]. Setting k = 1 gives Remove Duplicates from Sorted Array.


REVISION CHECKLIST

[ ] Explain why the look-back is on the write side.
[ ] Handle write < k.
[ ] Generalize to k copies.
[ ] Return the new length.
[ ] State O(n) time and O(1) space.


INTERVIEW SOLUTION SELECTION

INTERVIEW BEST SOLUTION: Compare with nums[write - 2]. It is five lines, in place, and generalizes to any k.

ADDITIONAL IMPLEMENTATION: The Counter version and the run-count version are included for comparison and are verified against the optimal version.

"""

import random
from collections import Counter
from bisect import bisect_left, bisect_right


def remove_duplicates(nums: list[int], k: int = 2) -> int:
    write = 0
    for x in nums:
        if write < k or x != nums[write - k]:
            nums[write] = x
            write += 1
    return write


class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        return remove_duplicates(nums, 2)


def run_tests() -> None:
    nums = [1, 1, 1, 2, 2, 3]
    k = remove_duplicates(nums)
    assert k == 5 and nums[:k] == [1, 1, 2, 2, 3]
    nums = [0, 0, 1, 1, 1, 1, 2, 3, 3]
    k = remove_duplicates(nums)
    assert k == 7 and nums[:k] == [0, 0, 1, 1, 2, 3, 3]
    nums = [1]
    assert remove_duplicates(nums) == 1
    nums = [1, 1, 1, 1]
    assert remove_duplicates(nums) == 2 and nums[:2] == [1, 1]
    nums = [1, 1, 1, 2, 2, 2]
    assert remove_duplicates(nums, 1) == 2 and nums[:2] == [1, 2]      # k = 1: Remove Duplicates I
    print("All Remove Duplicates from Sorted Array II test cases passed.")


# ADDITIONAL APPROACH IMPLEMENTATIONS
def remove_duplicates_counter(nums: list[int]) -> list[int]:
    """O(n) time and O(n) space: keep at most two copies of each value."""
    seen, result = Counter(), []
    for x in nums:
        if seen[x] < 2:
            result.append(x)
            seen[x] += 1
    return result


def remove_duplicates_run_count(nums: list[int]) -> int:
    """O(n) time and O(1) space: count the length of the current run."""
    if len(nums) <= 2:
        return len(nums)
    write, run = 1, 1
    for read in range(1, len(nums)):
        if nums[read] == nums[read - 1]:
            run += 1
        else:
            run = 1
        if run <= 2:
            nums[write] = nums[read]
            write += 1
    return write


def run_additional_tests() -> None:
    rng = random.Random(6)
    for _ in range(400):
        original = sorted(rng.randint(0, 5) for _ in range(rng.randint(1, 14)))
        expected = remove_duplicates_counter(original)
        a = list(original)
        ka = remove_duplicates(a)
        b = list(original)
        kb = remove_duplicates_run_count(b)
        assert ka == kb == len(expected)
        assert a[:ka] == b[:kb] == expected
    print("Counter, run-count and look-back Remove Duplicates II approaches passed (400 random tests).")


if __name__ == "__main__":
    run_tests()
    run_additional_tests()
