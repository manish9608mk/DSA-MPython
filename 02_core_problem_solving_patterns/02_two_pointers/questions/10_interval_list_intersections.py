"""
986. INTERVAL LIST INTERSECTIONS
LeetCode: https://leetcode.com/problems/interval-list-intersections/
Difficulty: Medium

PROBLEM
You are given two lists of closed intervals, firstList and secondList. Each list is pairwise disjoint and sorted. Return the intersection of the two interval lists. The intersection of two closed intervals [a, b] and [c, d] is [max(a, c), min(b, d)] when max(a, c) <= min(b, d), otherwise it is empty.

Example 1: firstList = [[0,2],[5,10],[13,23],[24,25]], secondList = [[1,5],[8,12],[15,24],[25,26]] -> [[1,2],[5,5],[8,10],[15,23],[24,24],[25,25]]
Example 2: firstList = [[1,3],[5,9]], secondList = [] -> []
Constraints: 0 <= lengths <= 1000, 0 <= start < end <= 10^9, each list is sorted and its intervals are disjoint.

PATTERN
Two Pointers on two sorted lists (like the merge step of merge sort)

APPROACH 1 — BRUTE FORCE ALL PAIRS
Compare every interval of the first list with every interval of the second list and collect the non-empty intersections.
Time O(m * n), space O(1) extra.

APPROACH 2 — BINARY SEARCH IN THE OTHER LIST
For every interval of the first list, binary search the first interval of the second list that ends at or after its start, then collect all intervals that start at or before its end.
Time O(m log n + k) where k is the output size, space O(1) extra.

APPROACH 3 — TWO POINTERS (OPTIMAL)
Keep i and j. Compute the overlap [max(starts), min(ends)] and add it if valid. Then advance the pointer of the interval that ends first, because it cannot overlap with anything later in the other list.
Time O(m + n), space O(1) extra.

DRY RUN
A=[[0,2],[5,10]], B=[[1,5],[8,12]]: [0,2]&[1,5] -> [1,2]; A ends first (2<5) so i=1. [5,10]&[1,5] -> [5,5]; B ends first (5<10) so j=1. [5,10]&[8,12] -> [8,10]. A ends first -> done.

EDGE CASES
- One list empty.
- Touching endpoints produce a single-point interval: [1,5] and [5,8] -> [5,5].
- An interval fully contains several intervals of the other list.
- No overlap at all.

COMPLEXITY
O(m + n) time with two pointers. The output has at most m + n - 1 intervals.

INTERVIEW EXPLANATION
"Both lists are sorted and disjoint, so I walk them together with two pointers. For the current pair I compute the overlap as [max of starts, min of ends] and keep it if it is non-empty. Then I advance the pointer whose interval ends first, since that interval cannot intersect anything further in the other list. Each step advances one pointer, so it is O(m + n)."

COMMON MISTAKES
- Advancing the interval with the smaller start instead of the smaller end.
- Using < instead of <= when checking lo <= hi, losing single-point intersections.
- Advancing both pointers every time.


DETAILED STUDY NOTES — READ THIS BEFORE CODING

CORE IDEA

After computing the overlap of the current pair, the interval that finishes first is finished for good: later intervals of the other list start even later. Advancing exactly that pointer visits every possible overlapping pair.


APPROACH ANALYSIS

APPROACH 1 — BRUTE FORCE ALL PAIRS
Compare every interval of the first list with every interval of the second list and collect the non-empty intersections.
Time O(m * n), space O(1) extra.
Trade-off: Correct and simple, but ignores sortedness.

APPROACH 2 — BINARY SEARCH IN THE OTHER LIST
For every interval of the first list, binary search the first interval of the second list that ends at or after its start, then collect all intervals that start at or before its end.
Time O(m log n + k) where k is the output size, space O(1) extra.
Trade-off: Good when one list is much shorter than the other.

APPROACH 3 — TWO POINTERS (OPTIMAL)
Keep i and j. Compute the overlap [max(starts), min(ends)] and add it if valid. Then advance the pointer of the interval that ends first, because it cannot overlap with anything later in the other list.
Time O(m + n), space O(1) extra.
Trade-off: Linear and the standard interval merge pattern.


WHY THE RECOMMENDED APPROACH WORKS

Let A[i] and B[j] be the current intervals with A[i].end < B[j].end. Any later interval B[j+1] starts after B[j].end, which is greater than A[i].end, so it cannot overlap A[i]; also any earlier B intervals were already processed. Thus A[i] has no more overlaps and can be dropped. The symmetric case drops B[j]. Therefore every overlapping pair is examined exactly once.


STEP-BY-STEP THINKING

1. Note that both lists are sorted and disjoint.
2. Define the overlap formula and the validity check lo <= hi.
3. Use one pointer per list.
4. Advance the pointer whose interval ends first.
5. Stop when either list is exhausted.
6. Test touching endpoints and empty lists.


DRY RUN — DETAILED WALKTHROUGH

A = [[0,2],[5,10],[13,23],[24,25]], B = [[1,5],[8,12],[15,24],[25,26]]
i=0,j=0: lo=max(0,1)=1, hi=min(2,5)=2 -> add [1,2]. A ends first (2<5) -> i=1
i=1,j=0: lo=max(5,1)=5, hi=min(10,5)=5 -> add [5,5]. B ends first (5<10) -> j=1
i=1,j=1: lo=max(5,8)=8, hi=min(10,12)=10 -> add [8,10]. A ends first -> i=2
i=2,j=1: lo=13, hi=12 -> empty. B ends first (12<23) -> j=2
i=2,j=2: lo=15, hi=23 -> add [15,23]. A ends first -> i=3
i=3,j=2: lo=24, hi=24 -> add [24,24]. B ends first (24<25)? 25 > 24 so B[j] ends first -> j=3
i=3,j=3: lo=25, hi=25 -> add [25,25]. A ends first (25<26) -> i=4 -> stop


EDGE CASES TO TEST

- One list empty.
- Touching endpoints produce a single-point interval: [1,5] and [5,8] -> [5,5].
- An interval fully contains several intervals of the other list.
- No overlap at all.
- Identical intervals.


COMMON INTERVIEW MISTAKES

1. Advancing the interval with the smaller start instead of the smaller end.
2. Using < instead of <= when checking lo <= hi, losing single-point intersections.
3. Advancing both pointers every time.
4. Forgetting that the inputs are already sorted and sorting them again.


REUSABLE PATTERN TEMPLATE

i = j = 0
result = []
while i < len(A) and j < len(B):
    lo = max(A[i][0], B[j][0])
    hi = min(A[i][1], B[j][1])
    if lo <= hi:
        result.append([lo, hi])
    if A[i][1] < B[j][1]:
        i += 1
    else:
        j += 1


COMPLEXITY ANALYSIS

Brute force O(m * n). Binary search per interval O(m log n + k). Two pointers O(m + n) because each iteration advances one pointer and the total number of advances is at most m + n.


INTERVIEW EXPLANATION — SAY THIS OUT LOUD

"Both lists are sorted and disjoint, so I walk them together with two pointers. For the current pair I compute the overlap as [max of starts, min of ends] and keep it if it is non-empty. Then I advance the pointer whose interval ends first, since that interval cannot intersect anything further in the other list. Each step advances one pointer, so it is O(m + n)."


PATTERN MEMORY

Two sorted lists of intervals: compute the overlap, then advance the one that ends first. The same pattern merges intervals and finds common free time.


REVISION CHECKLIST

[ ] Overlap = [max starts, min ends] if lo <= hi.
[ ] Advance the interval that ends first.
[ ] Keep single-point intersections.
[ ] Do not sort again.
[ ] State O(m + n).


INTERVIEW SOLUTION SELECTION

INTERVIEW BEST SOLUTION: Two pointers, advancing the interval that ends first. It is linear, short and the expected interview solution.

ADDITIONAL IMPLEMENTATION: Brute force and the binary search version are included and compared with the optimal solution on random disjoint intervals.

"""

import random
from collections import Counter
from bisect import bisect_left, bisect_right


def interval_intersection(first: list[list[int]], second: list[list[int]]) -> list[list[int]]:
    i = j = 0
    result = []
    while i < len(first) and j < len(second):
        lo = max(first[i][0], second[j][0])
        hi = min(first[i][1], second[j][1])
        if lo <= hi:
            result.append([lo, hi])
        if first[i][1] < second[j][1]:
            i += 1
        else:
            j += 1
    return result


class Solution:
    def intervalIntersection(self, firstList: list[list[int]], secondList: list[list[int]]) -> list[list[int]]:
        return interval_intersection(firstList, secondList)


def run_tests() -> None:
    a = [[0, 2], [5, 10], [13, 23], [24, 25]]
    b = [[1, 5], [8, 12], [15, 24], [25, 26]]
    assert interval_intersection(a, b) == [[1, 2], [5, 5], [8, 10], [15, 23], [24, 24], [25, 25]]
    assert interval_intersection([[1, 3], [5, 9]], []) == []
    assert interval_intersection([], [[4, 8], [10, 12]]) == []
    assert interval_intersection([[1, 7]], [[3, 10]]) == [[3, 7]]
    assert interval_intersection([[1, 5]], [[5, 8]]) == [[5, 5]]
    assert interval_intersection([[1, 10]], [[2, 3], [5, 6]]) == [[2, 3], [5, 6]]
    print("All Interval List Intersections test cases passed.")


# ADDITIONAL APPROACH IMPLEMENTATIONS
def interval_intersection_brute_force(first, second):
    """O(m * n) time: test every pair."""
    result = []
    for a in first:
        for b in second:
            lo, hi = max(a[0], b[0]), min(a[1], b[1])
            if lo <= hi:
                result.append([lo, hi])
    return sorted(result)


def interval_intersection_binary_search(first, second):
    """O(m log n + k) time: binary search the first overlapping interval of the second list."""
    ends = [interval[1] for interval in second]
    result = []
    for a in first:
        j = bisect_left(ends, a[0])                 # first interval of second that ends at or after a.start
        while j < len(second) and second[j][0] <= a[1]:
            result.append([max(a[0], second[j][0]), min(a[1], second[j][1])])
            j += 1
    return result


def make_intervals(rng: random.Random, count: int) -> list[list[int]]:
    points = sorted(rng.sample(range(0, 60), 2 * count))
    return [[points[2 * k], points[2 * k + 1]] for k in range(count)]


def run_additional_tests() -> None:
    rng = random.Random(10)
    for _ in range(400):
        first = make_intervals(rng, rng.randint(0, 6))
        second = make_intervals(rng, rng.randint(0, 6))
        expected = interval_intersection_brute_force(first, second)
        assert sorted(interval_intersection(first, second)) == expected
        assert sorted(interval_intersection_binary_search(first, second)) == expected
    print("Brute force, binary search and two-pointer Interval List Intersections approaches passed (400 random tests).")


if __name__ == "__main__":
    run_tests()
    run_additional_tests()
