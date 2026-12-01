# 06_two_pointers / questions

18 two-pointer problems in your repo's solution-file format (long study notes in the docstring, then the code).
Every file contains **all approaches** (brute force, better, optimal), a LeetCode `Solution` class, `run_tests()`, extra approach implementations, and `run_additional_tests()` which **cross-checks every approach against each other on hundreds of random inputs**.

Run any file:  `python3 01_squares_of_a_sorted_array.py`  (it prints that all tests passed)

| # | File | LeetCode | Difficulty | Type | Approaches | Pattern |
|---|---|---|---|---|---|---|
| 01 | `01_squares_of_a_sorted_array.py` | 977 Squares of a Sorted Array | Easy | opposite ends | 3 | Two Pointers (opposite ends) + fill the answer from the back |
| 02 | `02_two_sum_ii_input_array_is_sorted.py` | 167 Two Sum II - Input Array Is Sorted | Medium | opposite ends | 4 | Two Pointers (opposite ends) on a sorted array |
| 03 | `03_reverse_vowels_of_a_string.py` | 345 Reverse Vowels of a String | Easy | opposite ends | 2 | Two Pointers (opposite ends) + in-place swap on a character list |
| 04 | `04_merge_strings_alternately.py` | 1768 Merge Strings Alternately | Easy | two strings | 3 | Two Pointers on two strings (one pointer per string) |
| 05 | `05_remove_element.py` | 27 Remove Element | Easy | same direction | 3 | Two Pointers (same direction: reader and writer), and the opposite-ends variant |
| 06 | `06_remove_duplicates_from_sorted_array_ii.py` | 80 Remove Duplicates from Sorted Array II | Medium | same direction | 3 | Two Pointers (reader and writer) with a look-back of k positions |
| 07 | `07_is_subsequence.py` | 392 Is Subsequence | Easy | two strings | 4 | Two Pointers on two strings (a matcher that only moves forward in both) |
| 08 | `08_intersection_of_two_arrays_ii.py` | 350 Intersection of Two Arrays II | Easy | two arrays | 3 | Two Pointers on two sorted arrays (or a frequency map) |
| 09 | `09_backspace_string_compare.py` | 844 Backspace String Compare | Easy | two strings (from the end) | 3 | Two Pointers from the END of both strings (skip deleted characters) |
| 10 | `10_interval_list_intersections.py` | 986 Interval List Intersections | Medium | two arrays | 3 | Two Pointers on two sorted lists (like the merge step of merge sort) |
| 11 | `11_boats_to_save_people.py` | 881 Boats to Save People | Medium | opposite ends (greedy) | 3 | Greedy + Sorting + Two Pointers (pair the heaviest with the lightest) |
| 12 | `12_minimize_maximum_pair_sum_in_array.py` | 1877 Minimize Maximum Pair Sum in Array | Medium | opposite ends (greedy) | 3 | Greedy + Sorting + Two Pointers (smallest with largest) |
| 13 | `13_3sum_closest.py` | 16 3Sum Closest | Medium | fix one + opposite ends | 3 | Sort + fix one element + Two Pointers on the rest |
| 14 | `14_valid_triangle_number.py` | 611 Valid Triangle Number | Medium | fix one + opposite ends | 3 | Sort + fix the largest side + Two Pointers counting in bulk |
| 15 | `15_number_of_subsequences_that_satisfy_the_given_sum_condition.py` | 1498 Number of Subsequences That Satisfy the Given Sum Condition | Medium | opposite ends (counting) | 3 | Sort + Two Pointers + powers of two (counting subsets in bulk) |
| 16 | `16_longest_mountain_in_array.py` | 845 Longest Mountain in Array | Medium | expand from a pivot | 3 | Two Pointers (expand left and right from each peak) in one pass |
| 17 | `17_shortest_unsorted_continuous_subarray.py` | 581 Shortest Unsorted Continuous Subarray | Medium | two passes | 3 | Two passes with running max and running min (two pointer boundaries) |
| 18 | `18_trapping_rain_water.py` | 42 Trapping Rain Water | Hard | opposite ends | 4 | Two Pointers (opposite ends) with running left max and right max |

## Suggested order

Start with 01 to 09 (warm-up and core), then 10 to 14 (standard), then 15 to 18 (harder). If you only have time for 8 problems, do: 02, 05, 06, 09, 13, 14, 16, 18.

## Two-pointer problems you already have in other folders (not repeated here)

Remove Duplicates from Sorted Array (26), Merge Sorted Array (88), Move Zeroes (283), Sort Colors (75), 3Sum (15), 4Sum (18), Container With Most Water (11), Valid Palindrome (125), Valid Palindrome II (680), Sort Array By Parity II (922).
