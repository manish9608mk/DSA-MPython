# DSA Pattern Cheat Sheet — Clue → Condition → Technique → Complexity → Example → Trap

> **Purpose:** A repository navigation and problem-recognition guide for Python DSA, from fundamentals to advanced software engineering interviews. Use it to choose an algorithm, not as a substitute for deriving and proving one.

## How to use this guide

1. Identify the object: array, string, contiguous subarray, subsequence, subset, linked list, tree, graph, interval, or stream.
2. Identify the task: existence, count, minimum/maximum, kth element, enumeration, shortest path, connectivity, or online queries.
3. Read the constraints: input size, value range, duplicates, signs, graph weights, number of queries, time and memory limits.
4. Use the clues to shortlist techniques. **Verify the required condition** before choosing one; words alone do not establish correctness.
5. Estimate complexity, open the linked topic folder, and derive the invariant or recurrence. Test edge cases and explain why the solution works.

**Priority:** E = essential interview pattern; H = high-value extension; A = advanced/specialized. Priorities are editorial recommendations, not guarantees of interview frequency.

**Notation:** n, m = input lengths; r,c = grid dimensions; V,E = vertices/edges; S,T = number of states/transitions; k = requested rank/window size or problem-specific parameter; u = number of distinct keys; t = records in one history; L = word/pattern length or maximum searched word length; B = bit width; R = numeric search/key range; W = DP capacity; D = digit count; q = queries/updates; h = tree height; N = total items across streams; C = coordinate magnitude; Tcheck/Tcount = cost of one feasibility/count operation. Complexity is time unless stated; hash operations are expected, and Python integer arithmetic is not constant-time for arbitrarily large integers. All LeetCode numbers are practice references, not claims that the repository contains those solutions.

**Navigation:** Each link is relative to `00_guide/pattern_cheatsheet_guide.md`. It targets an existing topic directory in the repository's current structure. Advanced patterns are mapped to the nearest relevant topic, not necessarily an existing individual template.

## Quick decision index

| Problem shape | Start here |
|---|---|
| Unsorted values, duplicates, frequencies | [Arrays, hashing and sorting](#1-arrays-hashing-and-sorting) |
| Contiguous region, pair/triplet, cumulative sums | [Two pointers, sliding window and prefix techniques](#2-two-pointers-sliding-window-and-prefix-techniques) |
| Sorted data, monotone feasible answer | [Binary search and ordered data](#3-binary-search-and-ordered-data) |
| Linked nodes, nesting, next greater, streaming rank | [Linked lists, stacks, queues and heaps](#4-linked-lists-stacks-queues-and-heaps) |
| Hierarchy, paths, prefix dictionary | [Trees, BSTs and tries](#5-trees-bsts-and-tries) |
| Enumerate possibilities, small masks | [Recursion, backtracking and bit manipulation](#6-recursion-backtracking-and-bit-manipulation) |
| Scheduling, overlap, local optimal choice | [Greedy, intervals and sweep line](#7-greedy-intervals-and-sweep-line) |
| Connectivity, dependencies, shortest paths | [Graphs and shortest paths](#8-graphs-and-shortest-paths) |
| Repeated optimal/counting subproblems | [Dynamic programming](#9-dynamic-programming) |
| Exact pattern matching, repeated strings | [Strings and pattern matching](#10-strings-and-pattern-matching) |
| Dynamic queries, rank counts | [Advanced data structures and offline queries](#11-advanced-data-structures-and-offline-queries) |
| Arithmetic or data structure API | [Mathematics and design patterns](#12-mathematics-and-design-patterns) |

---

## Master pattern tables

### 1. Arrays, hashing and sorting

| Priority | Clue / problem signal | Technique | Required condition / invariant | Time complexity | Repository folder | LeetCode | Common trap |
|---|---|---|---|---|---|---|---|
| E | Duplicate values, membership, repeated states | **Hash set** | Hashable keys; only presence needed | O(n) expected | [Hashing](../01_foundations/04_hashing/) | 217, 202 | Use tuples for composite keys; avoid unbounded state storage. |
| E | Frequency, complement, pair equals target | **Hash map / Counter** | Lookup depends on previously seen values or counts | O(n) expected | [Hashing](../01_foundations/04_hashing/) | 1, 242, 383 | Check complement before insertion when indices must differ. |
| E | Group equivalent strings or objects | **Canonical signature + hash map** | Equivalent objects have the same canonical key | O(nL) for fixed alphabet; O(nL log L) for sorting | [Hashing](../01_foundations/04_hashing/) · [Strings](../01_foundations/03_strings/) | 49 | Frequency tuple requires a fixed alphabet; sorted string works more generally. |
| E | Consecutive sequence in unsorted array | **Hash set + start-of-run scan** | Order does not matter; test predecessor absence | O(n) expected | [Hashing](../01_foundations/04_hashing/) | 128 | Only expand from sequence starts; deduplicate input. |
| E | Missing/duplicate values with relevant domain 1..n | **Index marking / cyclic placement** | Only values in 1..n map to indices; ignore or handle out-of-range values; mutation permitted | O(n) | [Arrays](../01_foundations/02_arrays/) · [Sorting](../02_core_problem_solving_patterns/01_sorting/) | 41, 448, 442 | LC 41 may contain arbitrary integers; guard index bounds and duplicate swaps. |
| E | Majority occurring more than half or one-third | **Boyer–Moore voting** | Threshold is > n/2 or generalized > n/k | O(n) for fixed k | [Arrays](../01_foundations/02_arrays/) | 169, 229 | Verify candidates when existence is not guaranteed. |
| E | Maximum contiguous subarray sum | **Kadane's algorithm** | Nonempty contiguous segment; additive objective | O(n) | [Arrays](../01_foundations/02_arrays/) · [DP](../04_advanced_problem_solving_patterns/06_dynamic_programming/) | 53, 918 | Initialize from first element for all-negative arrays; circular case needs special care. |
| H | Maximum contiguous product | **Track max and min ending here** | Negative values can swap extrema | O(n) | [Arrays](../01_foundations/02_arrays/) · [DP](../04_advanced_problem_solving_patterns/06_dynamic_programming/) | 152 | Keep previous max and min; handle zero. |
| E | Product of all except self | **Prefix and suffix accumulation** | Associative operation; avoid division if zeros or forbidden | O(n) | [Arrays](../01_foundations/02_arrays/) · [Prefix/difference](../02_core_problem_solving_patterns/04_prefix_sum_difference_array/) | 238 | Do not include current element; output space differs from auxiliary space. |
| H | Kth element, partition by rank | **Quickselect** | Only rank needed, not sorted output | Expected O(n); worst O(n²) | [Sorting](../02_core_problem_solving_patterns/01_sorting/) · [Arrays](../01_foundations/02_arrays/) | 215, 973 | Randomize pivot; handle duplicate pivot values. |
| H | Count inversions or important reverse pairs | **Modified merge sort** | Count cross-half pairs with monotonic comparisons | O(n log n) | [Sorting](../02_core_problem_solving_patterns/01_sorting/) · [Advanced DSA](../05_advanced_interview_preparation/01_advanced_dsa/) | 493, 315 | Count before merging; preserve original indices where needed. |
| H | Next lexicographic arrangement | **Next permutation** | Ordered elements; permutation can be modified | O(n) | [Arrays](../01_foundations/02_arrays/) · [Sorting](../02_core_problem_solving_patterns/01_sorting/) | 31 | Find rightmost ascent; reverse suffix, not sort unnecessarily. |
| H | Small integer key range, frequency-ranked values | **Counting sort / bucket grouping** | Key range or bucket structure is manageable | O(n+R) | [Sorting](../02_core_problem_solving_patterns/01_sorting/) · [Hashing](../01_foundations/04_hashing/) | 75, 347, 1122 | Large sparse key ranges waste memory; buckets need correct boundaries. |
| E | Transpose, rotate, traverse a matrix | **Index mapping / layer simulation** | Rectangular or square shape as required | O(rc) | [Arrays](../01_foundations/02_arrays/) | 48, 54, 73 | Separate row/column dimensions; handle single-row boundaries. |

### 2. Two pointers, sliding window and prefix techniques

| Priority | Clue / problem signal | Technique | Required condition / invariant | Time complexity | Repository folder | LeetCode | Common trap |
|---|---|---|---|---|---|---|---|
| E | Sorted pair/triplet with target sum | **Opposite-end pointers** | Moving a pointer changes the sum monotonically | O(n) pair; O(n²) triplet after sort | [Two pointers](../02_core_problem_solving_patterns/02_two_pointers/) · [Sorting](../02_core_problem_solving_patterns/01_sorting/) | 167, 15, 16 | Skip duplicates for unique results; sorting can destroy original indices. |
| E | Remove duplicates, move zeros, stable compaction | **Read/write pointers** | Can overwrite input without losing unread elements | O(n) | [Two pointers](../02_core_problem_solving_patterns/02_two_pointers/) | 26, 27, 283 | Return write count, not last index; preserve order when required. |
| H | Partition into three classes | **Dutch national flag** | Classification into three categories; stability not required | O(n) | [Two pointers](../02_core_problem_solving_patterns/02_two_pointers/) · [Sorting](../02_core_problem_solving_patterns/01_sorting/) | 75 | Do not advance scan after swapping from unknown right region. |
| E | Palindrome, compare from both ends | **Opposite-end scan** | Symmetric comparison; skip rules defined | O(n) | [Two pointers](../02_core_problem_solving_patterns/02_two_pointers/) · [Strings](../01_foundations/03_strings/) | 125, 680 | For one deletion, test both branches. |
| E | Is one string a subsequence of another? | **Same-direction pointers** | Order matters, contiguity does not | O(n+m) | [Two pointers](../02_core_problem_solving_patterns/02_two_pointers/) · [Strings](../01_foundations/03_strings/) | 392 | Advance pattern pointer only on match. |
| H | Water container or rainwater trapping | **Boundary two pointers** | Discard decision follows height/bound invariant | O(n) | [Two pointers](../02_core_problem_solving_patterns/02_two_pointers/) · [Arrays](../01_foundations/02_arrays/) | 11, 42 | Container area and trapped water have different invariants. |
| E | Contiguous segment of exactly k elements | **Fixed-size window** | Maintain aggregate when one enters and one leaves | O(n) with O(1) updates | [Sliding window](../02_core_problem_solving_patterns/03_sliding_window/) | 643, 1456 | Evaluate only after window reaches k; handle k>n. |
| E | Longest substring with distinct chars or bounded frequency | **Variable window: longest valid** | Invalidity cannot be repaired by extending right alone | O(n) expected with O(1) updates | [Sliding window](../02_core_problem_solving_patterns/03_sliding_window/) · [Hashing](../01_foundations/04_hashing/) | 3, 424, 1004, 904 | Shrink until valid; LC 424 stale-max optimization needs its specific proof. |
| E | Shortest segment satisfying coverage or positive sum threshold | **Variable window: shortest valid** | Feasibility persists under extension; for fixed right, once shrinking loses feasibility it cannot return | O(n) with constant-time aggregate updates | [Sliding window](../02_core_problem_solving_patterns/03_sliding_window/) | 76, 209 | Update answer while valid; shrink after recording; negatives may break sum version. |
| H | Count contiguous segments satisfying at most K | **Counting sliding window** | Every suffix of a valid window is valid; monotone left boundary; product example uses positive integers | O(n) expected | [Sliding window](../02_core_problem_solving_patterns/03_sliding_window/) | 713, 2302 | Add right-left+1 only when the suffix family is valid; handle impossible thresholds. |
| H | Count subarrays with exactly K distinct/odd elements | **atMost(K) minus atMost(K-1)** | Efficient atMost count exists for integer-valued property | O(n) expected | [Sliding window](../02_core_problem_solving_patterns/03_sliding_window/) · [Hashing](../01_foundations/04_hashing/) | 992, 1248 | Define atMost(negative K)=0; not a universal exact-sum technique. |
| E | Static range sum or many range sums | **Prefix sums** | Array unchanged between queries | 1D O(n) build; 2D O(rc) build; O(1) per query | [Prefix/difference](../02_core_problem_solving_patterns/04_prefix_sum_difference_array/) | 303, 304 | Use prefix of length n+1; 2D uses inclusion-exclusion. |
| E | Count subarrays with sum K, including negatives | **Prefix sum + frequency map** | Additive aggregate; need count of matching prior prefixes | O(n) expected | [Prefix/difference](../02_core_problem_solving_patterns/04_prefix_sum_difference_array/) · [Hashing](../01_foundations/04_hashing/) | 560, 930 | Seed {0:1}; query before inserting current prefix. |
| E | Longest subarray with equal counts or fixed sum | **Prefix sum + earliest-index map** | Equal prefix differences characterize target interval | O(n) expected | [Prefix/difference](../02_core_problem_solving_patterns/04_prefix_sum_difference_array/) · [Hashing](../01_foundations/04_hashing/) | 525, 325 | Seed {0:-1}; preserve first occurrence, not latest. |
| H | Subarray sum divisible by K | **Prefix remainder + map** | K nonzero; equal normalized remainders match | O(n) expected | [Prefix/difference](../02_core_problem_solving_patterns/04_prefix_sum_difference_array/) · [Hashing](../01_foundations/04_hashing/) | 974, 523 | LC 523 requires length >=2; store earliest index; normalize modulo where needed. |
| E | Many offline range increments | **Difference array** | Updates can be accumulated before final reconstruction | O(n+q) | [Prefix/difference](../02_core_problem_solving_patterns/04_prefix_sum_difference_array/) | 1109, 1094 | Use n+1 sentinel or bounds-check r+1; know inclusive/exclusive endpoints. |
| H | Count or maximize subarray XOR | **Prefix XOR + map / trie** | XOR cancellation; fixed-width representation for trie | O(n) expected count; O(nB) max | [Prefix/difference](../02_core_problem_solving_patterns/04_prefix_sum_difference_array/) · [Bit manipulation](../04_advanced_problem_solving_patterns/02_bit_manipulation/) · [Trie](../04_advanced_problem_solving_patterns/03_trie/) | 1442, 2588 | LC 1442 counts triplet splits: maintain both prefix occurrence counts and index sums; maximum XOR needs bitwise search. |
| H | Shortest subarray sum >= K with negative values | **Prefix sum + monotonic deque** | Maintain undominated prefix indices | O(n) | [Prefix/difference](../02_core_problem_solving_patterns/04_prefix_sum_difference_array/) · [Queue/deque](../03_data_structures/03_queue_deque/) | 862 | Pop front for feasible lengths; pop back for dominated prefix values. |
| H | Longest bounded max-min window | **Two monotonic deques + window** | Extrema can be updated on insertion and expiry | O(n) | [Sliding window](../02_core_problem_solving_patterns/03_sliding_window/) · [Queue/deque](../03_data_structures/03_queue_deque/) | 1438 | Store indices and evict expired indices from both deques. |

### 3. Binary search and ordered data

| Priority | Clue / problem signal | Technique | Required condition / invariant | Time complexity | Repository folder | LeetCode | Common trap |
|---|---|---|---|---|---|---|---|
| E | Find target, first/last occurrence, insertion index | **Binary search / lower and upper bounds** | Sorted order or monotone predicate | O(log n) | [Binary search](../02_core_problem_solving_patterns/05_binary_search/) | 704, 34, 35 | Keep interval convention consistent: closed or half-open. |
| E | Rotated sorted array | **Modified binary search** | At least one half identifiable as sorted, except ambiguity from duplicates | O(log n) distinct; O(n) worst with duplicates | [Binary search](../02_core_problem_solving_patterns/05_binary_search/) | 33, 81, 153 | Do not assume which half is sorted; duplicates may force shrinking. |
| H | Find peak or minimum by comparing neighbors | **Binary search on local slope** | Problem guarantees a valid peak or suitable structure | O(log n) | [Binary search](../02_core_problem_solving_patterns/05_binary_search/) | 162, 852 | Ensure mid+1 in bounds; not arbitrary hill climbing. |
| E | Minimum capacity/speed/time that works | **Binary search on first feasible answer** | Feasibility false→true over ordered answer range | O(Tcheck log R) | [Binary search](../02_core_problem_solving_patterns/05_binary_search/) · [Greedy/intervals](../04_advanced_problem_solving_patterns/04_greedy_intervals/) | 875, 1011, 410 | Prove monotonicity; bound answer; LC 410 standard greedy assumes nonnegative values. |
| E | Maximize minimum distance/size | **Binary search on last feasible answer** | Feasibility true→false as target increases | O(Tcheck log R) | [Binary search](../02_core_problem_solving_patterns/05_binary_search/) · [Greedy/intervals](../04_advanced_problem_solving_patterns/04_greedy_intervals/) | 1552, 2517 | Use upper mid with lo=mid in a closed last-true template. |
| H | Kth smallest in implicit sorted candidates | **Value-space binary search + counting** | Count of values <= x is monotone and efficient | O(Tcount log R) | [Binary search](../02_core_problem_solving_patterns/05_binary_search/) · [Heap](../03_data_structures/05_heap_priority_queue/) | 378, 719, 668 | Count duplicates; avoid enumerating all pair values. |
| H | Predecessor/successor, nearest ordered key | **Balanced ordered set / map** | Need dynamic ordering, not just exact membership | O(log n) per operation | [Advanced DSA](../05_advanced_interview_preparation/01_advanced_dsa/) | 220, 729 | Python bisect search is logarithmic but list insertion is linear. |
| H | Two sorted arrays, kth/median without merging | **Binary search on partition** | Sorted inputs; valid left/right partition | O(log min(n,m)) for median | [Binary search](../02_core_problem_solving_patterns/05_binary_search/) | 4 | Handle empty sides using sentinels; shorter array first. |

### 4. Linked lists, stacks, queues and heaps

| Priority | Clue / problem signal | Technique | Required condition / invariant | Time complexity | Repository folder | LeetCode | Common trap |
|---|---|---|---|---|---|---|---|
| E | Linked list cycle, middle, meeting point | **Fast and slow pointers (Floyd)** | Deterministic next pointer; two speeds | O(n) | [Linked list](../03_data_structures/01_linked_list/) · [Two pointers](../02_core_problem_solving_patterns/02_two_pointers/) | 141, 142, 876 | Cycle entry requires reset of one pointer; guard fast.next. |
| E | Nth from end, fixed gap | **Two pointers + dummy node** | Singly linked list; gap fixed | O(n) | [Linked list](../03_data_structures/01_linked_list/) · [Two pointers](../02_core_problem_solving_patterns/02_two_pointers/) | 19 | Deleting head is easier using a dummy node. |
| E | Reverse entire list, sublist, groups | **In-place link reversal** | Maintain previous/current/next pointers | O(n) | [Linked list](../03_data_structures/01_linked_list/) | 206, 92, 25 | Save next before relinking; reconnect group boundaries. |
| E | Merge sorted lists or detect intersection | **Pointer merge / head switching** | Sorted lists for merge; identity for intersection | O(n+m) | [Linked list](../03_data_structures/01_linked_list/) · [Two pointers](../02_core_problem_solving_patterns/02_two_pointers/) | 21, 160 | Compare node identity, not value, for intersection. |
| H | Random pointer, deep copy linked structure | **Map original to copy / interleaving** | Preserve graph identity; interleaving requires mutable simple list | O(n) expected | [Linked list](../03_data_structures/01_linked_list/) · [Hashing](../01_foundations/04_hashing/) | 138 | Avoid sharing original nodes; restore input if interleaving. |
| E | Balanced brackets, nesting, undo, expression processing | **Stack** | Last opened item must be resolved first | O(n) for brackets/RPN with bounded-cost tokens; decoding is output-sensitive | [Stack](../03_data_structures/02_stack_monotonic_stack/) | 20, 394, 150 | Check empty stack, operand order and integer division; repeated decoded strings may exceed input size. |
| E | Next greater/smaller, stock span, days warmer | **Monotonic stack** | Candidates dominated by newer elements can be discarded | O(n) amortized total | [Stack](../03_data_structures/02_stack_monotonic_stack/) | 739, 496, 901 | Choose strict vs non-strict comparison; store indices if distance needed. |
| H | Largest rectangle, contributions as min/max | **Monotonic stack boundaries** | Each index has nearest smaller/greater boundaries | O(n) | [Stack](../03_data_structures/02_stack_monotonic_stack/) | 84, 907, 2104 | For duplicates, use one strict and one non-strict boundary to avoid double counting. |
| E | Sliding window maximum/minimum | **Monotonic deque** | Need window extrema and expiry by index | O(n) | [Queue/deque](../03_data_structures/03_queue_deque/) · [Sliding window](../02_core_problem_solving_patterns/03_sliding_window/) | 239 | Remove expired front and dominated back; output only full windows. |
| E | FIFO processing, level order | **Queue / deque** | Process in arrival order | O(n) or O(V+E) | [Queue/deque](../03_data_structures/03_queue_deque/) | 933, 102 | Use collections.deque, not list.pop(0). |
| E | K largest, K smallest, streaming top K | **Bounded heap** | Only best K need retaining | O(n log(k+1)), O(k) space | [Heap](../03_data_structures/05_heap_priority_queue/) | 215, 703, 973 | Min-heap for k largest; max-heap for k smallest. |
| E | Top K frequent | **Frequency map + heap / buckets** | Rank by frequency, not raw key | Expected O(n+u log(k+1)) heap for constant-size keys; O(n+u) buckets for arbitrary ties | [Heap](../03_data_structures/05_heap_priority_queue/) · [Hashing](../01_foundations/04_hashing/) | 347, 692 | LC 692 requires lexical tie ordering; account for word comparisons and any tie sorting. |
| E | Median of incoming stream | **Two heaps** | Maintain ordered lower and upper halves | O(log n) insert, O(1) median | [Heap](../03_data_structures/05_heap_priority_queue/) | 295 | Sizes differ by at most one; lower max <= upper min. |
| H | Merge k sorted streams, smallest range | **Heap of current heads** | Each source sorted; next candidate follows its head | O(N log(k+1)) | [Heap](../03_data_structures/05_heap_priority_queue/) | 23, 632 | Push only next element from the popped source; track max for range. |
| H | Repeatedly process next earliest or highest priority | **Event/priority simulation** | Selection based on dynamic priority | Typically O(n log n) | [Heap](../03_data_structures/05_heap_priority_queue/) · [Greedy/intervals](../04_advanced_problem_solving_patterns/04_greedy_intervals/) | 1834, 2402 | Tie-breaking and time jumps must match problem rules. |
| H | Rearrange tasks/chars with cooldown | **Frequency heap + cooldown queue** | Repeated choices constrained by separation | O(n log(u+1)) when jumping idle periods; O(T+n log(u+1)) if simulating T time slots | [Heap](../03_data_structures/05_heap_priority_queue/) · [Queue/deque](../03_data_structures/03_queue_deque/) · [Greedy/intervals](../04_advanced_problem_solving_patterns/04_greedy_intervals/) | 621, 767 | Do not release a task before cooldown expires; detect impossibility. |

### 5. Trees, BSTs and tries

| Priority | Clue / problem signal | Technique | Required condition / invariant | Time complexity | Repository folder | LeetCode | Common trap |
|---|---|---|---|---|---|---|---|
| E | Tree height, balance, subtree aggregate | **Postorder DFS** | Parent answer combines child results | O(n) | [Tree/BST](../03_data_structures/04_binary_tree_bst/) · [Recursion](../01_foundations/05_recursion/) | 104, 110 | Define null base case; recursion depth may be n. |
| E | Diameter, maximum path sum | **Tree DFS + global/best aggregation** | Path may join branches at an internal node | O(n) | [Tree/BST](../03_data_structures/04_binary_tree_bst/) · [DP](../04_advanced_problem_solving_patterns/06_dynamic_programming/) | 543, 124 | Return one downward branch; separately update best complete path. |
| E | Root-to-leaf paths, target path sum | **Top-down DFS / backtracking** | Track state along root-to-current path | O(n) for existence; output-dependent for enumeration | [Tree/BST](../03_data_structures/04_binary_tree_bst/) · [Backtracking](../04_advanced_problem_solving_patterns/01_backtracking/) | 112, 113, 257 | A leaf has no children; undo shared path changes. |
| H | Count downward paths with sum K | **Tree prefix sum + frequency map** | Paths start/end on same root-to-node chain | O(n) expected | [Tree/BST](../03_data_structures/04_binary_tree_bst/) · [Prefix/difference](../02_core_problem_solving_patterns/04_prefix_sum_difference_array/) · [Hashing](../01_foundations/04_hashing/) | 437 | Remove current prefix on returning so sibling branches do not mix. |
| E | Lowest common ancestor | **Recursive split / BST ordering** | Nodes in tree; use BST rule only if ordered | O(n) general; O(h) BST | [Tree/BST](../03_data_structures/04_binary_tree_bst/) | 236, 235 | If existence not guaranteed, verify both nodes found. |
| E | Level order, views, zigzag, minimum depth | **Tree BFS** | Need processing grouped by distance from root | O(n) | [Tree/BST](../03_data_structures/04_binary_tree_bst/) · [Queue/deque](../03_data_structures/03_queue_deque/) | 102, 103, 199, 111 | Snapshot level size; minimum depth stops at actual leaf. |
| H | Tree width, position-based queries | **BFS with conceptual indices** | Positions in complete-tree indexing | O(n) | [Tree/BST](../03_data_structures/04_binary_tree_bst/) · [Queue/deque](../03_data_structures/03_queue_deque/) | 662 | Normalize per level to limit integer growth. |
| E | BST kth smallest, validate, range | **Inorder / propagated bounds** | BST global ordering property and duplicate policy | O(n) worst; kth O(h+k) | [Tree/BST](../03_data_structures/04_binary_tree_bst/) | 230, 98, 938 | Checking only parent-child comparisons misses invalid descendants. |
| H | Construct tree from traversals | **Recursion + index map** | Traversals consistent; unique values for simple map | O(n) expected | [Tree/BST](../03_data_structures/04_binary_tree_bst/) · [Recursion](../01_foundations/05_recursion/) | 105, 106 | Separate preorder/postorder direction and inorder boundaries. |
| H | Serialize/deserialize, flatten tree | **DFS/BFS structural encoding** | Preserve nulls or another unambiguous representation | O(n) | [Tree/BST](../03_data_structures/04_binary_tree_bst/) · [Design](../05_advanced_interview_preparation/03_design_problems/) | 297, 114 | Do not lose null structure; serialization and decoding must agree. |
| H | Select/skip tree nodes or subtree states | **Tree DP** | Independent child solutions conditioned on parent state | O(n) for constant states | [Tree/BST](../03_data_structures/04_binary_tree_bst/) · [DP](../04_advanced_problem_solving_patterns/06_dynamic_programming/) | 337, 968 | Distinguish selected, unselected or covered states; not all tree DP has two states. |
| A | Repeated ancestor queries / LCA | **Binary lifting** | Static rooted tree; preprocess powers of two | O(n log n) build, O(log n) query | [Tree/BST](../03_data_structures/04_binary_tree_bst/) · [Advanced DSA](../05_advanced_interview_preparation/01_advanced_dsa/) | 1483, 2846 | Handle nonexistent ancestor; log table must cover max query depth. |
| E | Prefix search, autocomplete, dictionary | **Character trie** | Shared prefixes; alphabet mapping known | O(L) exact/prefix lookup or insert; wildcard search may branch exponentially | [Trie](../04_advanced_problem_solving_patterns/03_trie/) | 208, 211 | LC 211 wildcard lookup is bounded by visited trie nodes, not simply O(L). |
| H | Find dictionary words on board | **Trie + grid backtracking** | Prune path if not a dictionary prefix | Worst O(rc·4^L), tighter with no revisit/pruning | [Trie](../04_advanced_problem_solving_patterns/03_trie/) · [Backtracking](../04_advanced_problem_solving_patterns/01_backtracking/) | 212 | Restore visited cells; deduplicate found words; pruning must preserve valid descendants. |
| A | Maximum XOR pair/query | **Binary trie** | Prefer opposite bit at each high-to-low position | LC 421 O(nB); LC 1707 O(n log n+q log q+(n+q)B) | [Trie](../04_advanced_problem_solving_patterns/03_trie/) · [Bit manipulation](../04_advanced_problem_solving_patterns/02_bit_manipulation/) | 421, 1707 | Fix bit width and sign; LC 1707 sorts values and query limits before insertion. |

### 6. Recursion, backtracking and bit manipulation

| Priority | Clue / problem signal | Technique | Required condition / invariant | Time complexity | Repository folder | LeetCode | Common trap |
|---|---|---|---|---|---|---|---|
| E | Compute smaller version of same problem | **Recursion / divide and conquer** | Strictly decreasing problem size; combine subresults | Problem-dependent | [Recursion](../01_foundations/05_recursion/) | 50, 104 | Base case, progress and stack depth; avoid needless slicing. |
| E | Generate all subsets or combinations | **Choose/explore/undo backtracking** | Need actual outputs, not just count | O(n·2^n) for all subsets | [Backtracking](../04_advanced_problem_solving_patterns/01_backtracking/) | 78, 77, 90 | Copy mutable path; skip equal choices at same depth for unique results. |
| E | Generate all permutations | **Used flags / swap backtracking** | Each element used exactly once | O(n·n!) for full enumeration | [Backtracking](../04_advanced_problem_solving_patterns/01_backtracking/) | 46, 47 | Restore state; duplicate handling must be depth-specific. |
| E | Combination sum or constrained selections | **Backtracking + pruning** | Search choices; pruning must not remove valid answers | Exponential / output-sensitive | [Backtracking](../04_advanced_problem_solving_patterns/01_backtracking/) | 39, 40, 216 | Distinguish reuse from use-once; positive sums needed for common pruning. |
| H | Word search, Sudoku, N-Queens | **Constraint backtracking** | Feasible partial state can be checked incrementally | Exponential worst case | [Backtracking](../04_advanced_problem_solving_patterns/01_backtracking/) | 79, 37, 51 | Undo each mutation; mark visited before recursing. |
| E | One odd-frequency number, XOR cancellation | **XOR accumulation** | Pairs cancel; exact multiplicity assumptions hold | O(n) | [Bit manipulation](../04_advanced_problem_solving_patterns/02_bit_manipulation/) | 136, 260 | LC 260 needs split by distinguishing bit; triples need different technique. |
| E | Power of two, count set bits, bit mask tests | **Bit operations** | Nonnegative/fixed-width integer assumptions as appropriate | O(B) worst for one bit scan; LC 338 O(n) total using DP | [Bit manipulation](../04_advanced_problem_solving_patterns/02_bit_manipulation/) | 231, 191, 338 | Require n>0 for power of two; negative integers need explicit width; counting bits for all values includes output size. |
| H | Enumerate subsets of a small set | **Bitmask / submask iteration** | n small enough for 2^n states | O(n·2^n) enumeration; all mask-submask pairs O(3^n) | [Bit manipulation](../04_advanced_problem_solving_patterns/02_bit_manipulation/) · [Backtracking](../04_advanced_problem_solving_patterns/01_backtracking/) | 78, 1863 | Submask zero handling; outputting each subset costs its size. |
| A | n around 30–44, subset sums closest to target | **Meet in the middle** | Split independent choices; combine sorted/hash half results | O(n·2^(n/2)) typical with sorting; O(2^(n/2)) stored sums | [Advanced DSA](../05_advanced_interview_preparation/01_advanced_dsa/) · [Bit manipulation](../04_advanced_problem_solving_patterns/02_bit_manipulation/) | 1755, 2035 | Account for uneven halves, selected cardinality and memory; storing full subsets can cost extra. |

### 7. Greedy, intervals and sweep line

| Priority | Clue / problem signal | Technique | Required condition / invariant | Time complexity | Repository folder | LeetCode | Common trap |
|---|---|---|---|---|---|---|---|
| E | Merge/insert overlapping intervals | **Sort by start and scan** | Overlap semantics known; merge union of intervals | O(n log n) | [Greedy/intervals](../04_advanced_problem_solving_patterns/04_greedy_intervals/) · [Sorting](../02_core_problem_solving_patterns/01_sorting/) | 56, 57 | Touching intervals depend on endpoint convention; LC 57 input already sorted. |
| E | Max nonoverlapping intervals, remove fewest; minimum stabbing points | **Sort by finish time** | Unweighted selection uses earliest finish; stabbing uses earliest right endpoint with appropriate endpoint semantics | O(n log n) | [Greedy/intervals](../04_advanced_problem_solving_patterns/04_greedy_intervals/) | 435, 452 | LC 435 permits touching compatible intervals; LC 452 closed intervals sharing an endpoint can share an arrow. |
| H | Minimum rooms/resources or maximum overlap | **Sweep line / min-heap of end times** | Events can be sorted; endpoints consistently handled | O(n log n) | [Greedy/intervals](../04_advanced_problem_solving_patterns/04_greedy_intervals/) · [Heap](../03_data_structures/05_heap_priority_queue/) | 2406, 253 | Closed intervals process starts before ends at equal time; half-open often reverse. |
| H | Weighted interval scheduling / maximize profit | **Sort + DP + binary search** | Rewards vary; need best compatible earlier job | O(n log n) | [DP](../04_advanced_problem_solving_patterns/06_dynamic_programming/) · [Binary search](../02_core_problem_solving_patterns/05_binary_search/) · [Greedy/intervals](../04_advanced_problem_solving_patterns/04_greedy_intervals/) | 1235 | Earliest finish greedy is not sufficient for weighted rewards. |
| E | Can reach end / fewest jumps | **Greedy frontier** | Forward reachability is monotone within covered range | O(n) | [Greedy/intervals](../04_advanced_problem_solving_patterns/04_greedy_intervals/) | 55, 45 | Detect unreachable cases if not guaranteed; count layers correctly. |
| H | Circular route with fuel/cost | **Greedy reset + total balance** | Net resource additive; total nonnegative permits a start in standard problem | O(n) | [Greedy/intervals](../04_advanced_problem_solving_patterns/04_greedy_intervals/) | 134 | Check total separately from running balance. |
| H | Partition labels, cover segments | **Greedy farthest necessary end** | All future occurrences/endpoints constrain current segment | O(n) expected | [Greedy/intervals](../04_advanced_problem_solving_patterns/04_greedy_intervals/) · [Hashing](../01_foundations/04_hashing/) | 763 | Update farthest endpoint before closing partition. |
| H | Match resources to requirements, minimum penalty | **Sort and greedy matching** | Exchange argument proves sorted pairing safe | O(n log n) | [Greedy/intervals](../04_advanced_problem_solving_patterns/04_greedy_intervals/) · [Two pointers](../02_core_problem_solving_patterns/02_two_pointers/) | 455, 881 | Pairing rules differ; avoid assuming local choice always wins. |
| A | Track active intervals or events across coordinates | **Sweep line + ordered structure** | Answer changes only at events; dynamic active set needed | O(n log n) typical | [Advanced DSA](../05_advanced_interview_preparation/01_advanced_dsa/) · [Greedy/intervals](../04_advanced_problem_solving_patterns/04_greedy_intervals/) · [Heap](../03_data_structures/05_heap_priority_queue/) | 218, 1851 | Tie handling; remove stale active items lazily when valid. |

### 8. Graphs and shortest paths

| Priority | Clue / problem signal | Technique | Required condition / invariant | Time complexity | Repository folder | LeetCode | Common trap |
|---|---|---|---|---|---|---|---|
| E | Islands, connected components, reachability | **DFS / BFS flood fill** | Edges implicit or explicit; directedness known | O(V+E), grid O(rc) | [Graphs](../04_advanced_problem_solving_patterns/05_graphs/) · [Queue/deque](../03_data_structures/03_queue_deque/) | 200, 547, 733 | Mark visited; avoid recursion overflow; count each component once. |
| E | Repeated connectivity, merging groups | **Disjoint set union (DSU)** | Union/connectivity queries; undirected connectivity | O(alpha(V)) amortized per op | [Graphs](../04_advanced_problem_solving_patterns/05_graphs/) | 684, 721, 1319 | Union roots; DSU does not answer general directed reachability or deletions. |
| E | Fewest edges, steps, moves with equal unit costs | **BFS** | Unweighted or uniform edge cost | O(V+E) | [Graphs](../04_advanced_problem_solving_patterns/05_graphs/) · [Queue/deque](../03_data_structures/03_queue_deque/) | 752, 1091 | Mark state visited on enqueue; state must include all relevant variables. |
| E | Nearest of many sources, spread simultaneously | **Multi-source BFS** | Unit edge costs; initial sources have same distance | O(V+E) | [Graphs](../04_advanced_problem_solving_patterns/05_graphs/) · [Queue/deque](../03_data_structures/03_queue_deque/) | 994, 542, 286 | Enqueue all sources initially; not one BFS per source. |
| H | Shortest path with two known endpoints | **Bidirectional BFS** | Unit costs; reverse neighbors available and manageable frontier | O(V+E) worst; often fewer expansions | [Graphs](../04_advanced_problem_solving_patterns/05_graphs/) · [Queue/deque](../03_data_structures/03_queue_deque/) | 127, 752 | Expand a complete layer; directed reverse traversal needs reverse edges. |
| H | Minimum cost with edges of 0 or 1 | **0-1 BFS** | Every edge weight exactly 0 or 1 | O(V+E) | [Graphs](../04_advanced_problem_solving_patterns/05_graphs/) · [Queue/deque](../03_data_structures/03_queue_deque/) | 1368, 2290 | Relax distance; zero goes front, one goes back; skip stale work. |
| E | Shortest weighted path, all edge costs nonnegative | **Dijkstra + min-heap** | Nonnegative additive costs (or valid monotone generalized cost) | Lazy heap O(V+E log(E+1)); often O((V+E) log V) on simple graphs | [Graphs](../04_advanced_problem_solving_patterns/05_graphs/) · [Heap](../03_data_structures/05_heap_priority_queue/) | 743, 1631, 1514 | Skip stale distances; minimax/max-probability variants need adapted relaxation. |
| H | Negative edges or at most K edges | **Bellman–Ford / layered relaxation** | No reachable negative cycle for finite unrestricted shortest paths; fixed rounds for edge bound | O(VE) standard in-place unrestricted; O(K(V+E)) for K copied-array rounds | [Graphs](../04_advanced_problem_solving_patterns/05_graphs/) · [DP](../04_advanced_problem_solving_patterns/06_dynamic_programming/) | 787 | For K stops allow K+1 edges; copied layers prevent using too many edges. Detect relevant negative cycles for unrestricted paths. |
| H | All-pairs shortest paths on small dense graph | **Floyd–Warshall** | V manageable; negative edges OK without negative cycles | O(V³) time, O(V²) space | [Graphs](../04_advanced_problem_solving_patterns/05_graphs/) · [DP](../04_advanced_problem_solving_patterns/06_dynamic_programming/) | 1334, 2976 | Intermediate vertex must be outer loop; guard infinity for negative edges. |
| E | Prerequisites, dependency ordering, DAG | **Topological sort (Kahn/DFS)** | Directed acyclic graph for full ordering | O(V+E) | [Graphs](../04_advanced_problem_solving_patterns/05_graphs/) · [Queue/deque](../03_data_structures/03_queue_deque/) | 207, 210, 802 | Check processed count; [a,b] prerequisite convention usually b→a. |
| H | Directed cycle, undirected cycle | **DFS colors / parent tracking / DSU** | Choose by graph type | O(V+E) for DFS | [Graphs](../04_advanced_problem_solving_patterns/05_graphs/) | 207, 684 | Directed visited alone does not distinguish active path; undirected skip parent edge (edge ID for multigraph). |
| E | Bipartition / two-color constraint | **BFS or DFS coloring** | No odd cycle in undirected constraint graph | O(V+E) | [Graphs](../04_advanced_problem_solving_patterns/05_graphs/) | 785, 886 | Start every uncolored component; same-color edge invalidates. |
| E | Connect all vertices with minimum total edge weight | **Minimum spanning tree (Kruskal/Prim)** | Undirected weighted connected graph for one tree | Kruskal O(E log(E+1)); indexed heap Prim O(E log V); dense Prim O(V²) | [Graphs](../04_advanced_problem_solving_patterns/05_graphs/) · [Heap](../03_data_structures/05_heap_priority_queue/) | 1584, 1135 | Check connectivity; LC 1584 can use dense Prim without materializing all pair edges; MST is not shortest paths. |
| H | Keys, limited obstacles, fuel or masks affect movement | **State-space BFS / Dijkstra** | Full state captures future options; weights determine search | O(S+T) BFS; heap Dijkstra O((S+T) log S) | [Graphs](../04_advanced_problem_solving_patterns/05_graphs/) · [DP](../04_advanced_problem_solving_patterns/06_dynamic_programming/) · [Bit manipulation](../04_advanced_problem_solving_patterns/02_bit_manipulation/) | 864, 1293, 787 | Visited by position alone loses distinct states; prune only proven dominated states. |
| H | Longest path or number of paths in DAG | **Topological DP / memoized DFS** | Transitions acyclic | O(V+E) | [Graphs](../04_advanced_problem_solving_patterns/05_graphs/) · [DP](../04_advanced_problem_solving_patterns/06_dynamic_programming/) | 329, 2050, 2328 | General longest simple path is not efficiently solved by ordinary topological DP. |
| A | Critical edge or articulation point | **Low-link DFS (Tarjan-style)** | Undirected graph for bridges/articulation points | O(V+E) | [Graphs](../04_advanced_problem_solving_patterns/05_graphs/) · [Advanced DSA](../05_advanced_interview_preparation/01_advanced_dsa/) | 1192, 1568 | Use discovery vs low times correctly; handle root and parallel edges. |
| A | Mutually reachable vertices in directed graph | **Strongly connected components (Kosaraju/Tarjan)** | Directed reachability equivalence | O(V+E) | [Graphs](../04_advanced_problem_solving_patterns/05_graphs/) · [Advanced DSA](../05_advanced_interview_preparation/01_advanced_dsa/) | 2360, 2127 | LC examples have functional-graph structure and simpler alternatives; SCC is a general approach. |
| A | Use each edge exactly once | **Eulerian trail (Hierholzer)** | Degree and connectivity conditions for an Euler trail | O(V+E); sorting adds cost | [Graphs](../04_advanced_problem_solving_patterns/05_graphs/) · [Advanced DSA](../05_advanced_interview_preparation/01_advanced_dsa/) | 332, 2097 | Use every edge, not every vertex; lexicographic requirements need ordered edges. |
| A | Maximum assignment, capacity, matching | **Bipartite matching / max flow** | Matching/network model faithfully captures constraints | Algorithm-dependent; Hopcroft–Karp O(E sqrt(V)) | [Graphs](../04_advanced_problem_solving_patterns/05_graphs/) · [Advanced DSA](../05_advanced_interview_preparation/01_advanced_dsa/) | 1820, 1349 | Distinguish matching from greedy; not every capacity problem is simple matching. |

### 9. Dynamic programming

| Priority | Clue / problem signal | Technique | Required condition / invariant | Time complexity | Repository folder | LeetCode | Common trap |
|---|---|---|---|---|---|---|---|
| E | Repeated subproblems, count ways, min/max choice | **Memoization / tabulation** | State captures all needed history; recurrence well-founded | O(states × transitions per state) | [DP](../04_advanced_problem_solving_patterns/06_dynamic_programming/) · [Recursion](../01_foundations/05_recursion/) | 70, 198, 91 | Define state, base case, transition, evaluation order and answer before coding. |
| E | Pick/skip adjacent elements | **1D take/skip DP** | Local dependency on earlier states | O(n) | [DP](../04_advanced_problem_solving_patterns/06_dynamic_programming/) | 198, 213, 740 | Circular input needs split cases; do not mix forbidden choices. |
| E | Subset sum, equal partition, each item at most once | **0/1 knapsack DP** | Integer bounded capacity/target; each item unique use | O(nW) one capacity; LC 474 O(N·M·Z + total characters) for M zero and Z one capacity | [DP](../04_advanced_problem_solving_patterns/06_dynamic_programming/) | 416, 474, 494 | Iterate capacities backwards for use-once DP; handle zeros and multiple resource dimensions. |
| E | Coins/items reusable, minimum coins or combinations | **Unbounded knapsack** | Positive item sizes for standard capacity DP | O(nW) pseudo-polynomial | [DP](../04_advanced_problem_solving_patterns/06_dynamic_programming/) | 322, 518 | Capacity often forward; loop nesting determines combinations vs ordered sequences. |
| E | Grid paths or minimum path cost | **Grid DP** | Moves create acyclic dependency order | O(rc) | [DP](../04_advanced_problem_solving_patterns/06_dynamic_programming/) | 62, 63, 64 | Initialize blocked or unreachable boundaries properly; cycles need graph methods. |
| E | Two strings, LCS, edit distance | **2D sequence DP** | State uses prefixes/suffixes of two sequences | O(nm) | [DP](../04_advanced_problem_solving_patterns/06_dynamic_programming/) · [Strings](../01_foundations/03_strings/) | 1143, 72, 583 | Use dimensions n+1,m+1; distinguish subsequence and substring. |
| H | Longest increasing subsequence / envelopes | **LIS DP or patience-style binary search** | Need increasing sequence; sortable dimensions may need tie policy | O(n²) or O(n log n) | [DP](../04_advanced_problem_solving_patterns/06_dynamic_programming/) · [Binary search](../02_core_problem_solving_patterns/05_binary_search/) | 300, 354 | Strict LIS uses lower bound; tails array itself need not be a valid LIS. |
| H | Count or reconstruct longest increasing subsequence | **LIS DP with counts/predecessors** | Need more than just length | O(n²) standard | [DP](../04_advanced_problem_solving_patterns/06_dynamic_programming/) | 673, 300 | When tied length, add counts; simple tails array insufficient. |
| E | Stock buy/sell with cooldown, fee or limited trades | **State-machine DP** | State includes holding status and required transaction/cooldown history | O(nk) for k trades; O(n) constant states | [DP](../04_advanced_problem_solving_patterns/06_dynamic_programming/) | 121, 309, 714, 188 | Use previous states or proven-safe update order; define what counts as a transaction. |
| H | Optimal result over contiguous interval or split point | **Interval DP** | Subproblem on [l,r] combines smaller intervals | O(n³) typical | [DP](../04_advanced_problem_solving_patterns/06_dynamic_programming/) | 312, 1039, 516 | Iterate increasing interval length; choose first/last operation carefully. |
| H | Palindromic substrings/subsequences | **Interval DP / center expansion** | Contiguous for substring, skipping allowed for subsequence | O(n²) typical | [DP](../04_advanced_problem_solving_patterns/06_dynamic_programming/) · [Strings](../01_foundations/03_strings/) | 5, 647, 516 | Center expansion does not solve subsequence; odd/even centers. |
| H | Partition prefix into valid pieces | **Prefix DP + lookup/trie** | Last segment can be separated from earlier optimal prefix | O(n²) candidate boundaries; substring copying/hashing may add O(n) per candidate; trie scan O(nL) plus build | [DP](../04_advanced_problem_solving_patterns/06_dynamic_programming/) · [Trie](../04_advanced_problem_solving_patterns/03_trie/) | 139, 132, 1043 | Substring construction/checking may add cost; use correct impossible sentinel. |
| H | Visit all nodes/items with order-dependent cost | **Bitmask DP** | Small n and visited set plus last/state suffices | O(n²·2^n) typical | [DP](../04_advanced_problem_solving_patterns/06_dynamic_programming/) · [Bit manipulation](../04_advanced_problem_solving_patterns/02_bit_manipulation/) | 943, 847 | LC 847 naturally uses BFS over masks; do not confuse shortest walk with simple path. |
| A | Count numbers in range satisfying digit constraints | **Digit DP** | Prefix digit state with tight/started flags and constraint state | O(D·states·10) typical | [DP](../04_advanced_problem_solving_patterns/06_dynamic_programming/) · [Math](../05_advanced_interview_preparation/02_math_and_number_theory/) | 233, 2376, 902 | Leading zeros and zero itself; use F(R)-F(L-1) for inclusive range. |
| H | Tree optimization with parent/child states | **Tree DP** | Rooted tree; combine child states independently where valid | O(n) for fixed states | [DP](../04_advanced_problem_solving_patterns/06_dynamic_programming/) · [Tree/BST](../03_data_structures/04_binary_tree_bst/) | 337, 968 | Tree states must cover all cases; track unreachable states explicitly. |
| A | Repeated count of assignments with small alphabet/states | **Profile / compressed state DP** | Small frontier, state describes only future-relevant boundary | O(n·states·transitions) | [DP](../04_advanced_problem_solving_patterns/06_dynamic_programming/) · [Bit manipulation](../04_advanced_problem_solving_patterns/02_bit_manipulation/) | 1349, 1659 | State encoding and transition validity matter; complexity exponential in frontier width. |

### 10. Strings and pattern matching

| Priority | Clue / problem signal | Technique | Required condition / invariant | Time complexity | Repository folder | LeetCode | Common trap |
|---|---|---|---|---|---|---|---|
| E | Substring pattern occurrence | **KMP / Z algorithm** | Exact sequence match; reuse prefix-match information | O(n+m) | [Strings](../01_foundations/03_strings/) · [Advanced DSA](../05_advanced_interview_preparation/01_advanced_dsa/) | 28, 1392 | Prefix function is not the Z array; separator must not collide for concatenation. |
| H | Repeated substring pattern / longest border | **Prefix function / period test** | Need proper prefix equal to suffix or periodicity | O(n) | [Strings](../01_foundations/03_strings/) | 459, 1392 | For repetition require period divides length; nonzero border alone not sufficient. |
| H | Compare many substrings / repeated blocks | **Rolling hash** | Probabilistic equality acceptable or exact verification added | O(n) hash build, O(1) hash query; exact verification can cost substring length | [Strings](../01_foundations/03_strings/) · [Advanced DSA](../05_advanced_interview_preparation/01_advanced_dsa/) | 187, 1044 | Hash equality is not proof of exact equality; double hashing reduces but does not eliminate collisions. |
| A | Longest palindromic substring in linear time | **Manacher's algorithm** | Exact palindrome radii with mirror reuse | O(n) | [Strings](../01_foundations/03_strings/) · [Advanced DSA](../05_advanced_interview_preparation/01_advanced_dsa/) | 5, 647 | Handle even and odd centers; map transformed indices back correctly. |

### 11. Advanced data structures and offline queries

| Priority | Clue / problem signal | Technique | Required condition / invariant | Time complexity | Repository folder | LeetCode | Common trap |
|---|---|---|---|---|---|---|---|
| H | Point updates + range sums / prefix counts | **Fenwick tree (BIT)** | Standard sum updates and range queries use additive inverses; variants have different restrictions | O(log n) per update/query | [Advanced DSA](../05_advanced_interview_preparation/01_advanced_dsa/) · [Prefix/difference](../02_core_problem_solving_patterns/04_prefix_sum_difference_array/) | 307, 315 | Standard template 1-based; coordinate compression for large values. |
| H | Point updates + range min/max/sum/custom merge | **Segment tree** | Associative merge and identity element | O(n) build, O(log n) operation | [Advanced DSA](../05_advanced_interview_preparation/01_advanced_dsa/) | 307, 3161 | Respect range convention; correct identity for negative values. |
| A | Many interleaved range updates and range queries | **Lazy segment tree** | Update can be composed and applied to aggregate | O(log n) typical per op | [Advanced DSA](../05_advanced_interview_preparation/01_advanced_dsa/) | 699, 2569 | Propagate pending operations; assignment and addition composition differ. |
| H | Large sparse values, ranks, relative order | **Coordinate compression** | Only ordering/equality needed, not physical distance unless retained | O(n log n) preprocessing | [Advanced DSA](../05_advanced_interview_preparation/01_advanced_dsa/) · [Sorting](../02_core_problem_solving_patterns/01_sorting/) | 315, 327 | Distinct sorted values; preserve actual gap lengths for geometric ranges. |
| A | Static range minimum/maximum/GCD many queries | **Sparse table** | Idempotent associative operation for O(1) overlapping queries | O(n log n) build, O(1) RMQ | [Advanced DSA](../05_advanced_interview_preparation/01_advanced_dsa/) | 2940 | Example can also use other structures; overlapping blocks are not valid for sums. |
| A | Offline range queries where add/remove is cheap | **Mo's algorithm** | All queries known; no online dependency; reversible updates | O((n+q)sqrt(n)·Tmove) typical | [Advanced DSA](../05_advanced_interview_preparation/01_advanced_dsa/) | 2080 (contrast exercise; indexed positions + binary search preferred) | For a genuine Mo drill, answer offline distinct-count queries with reversible frequencies; do not force Mo on LC 2080. |
| H | Count smaller numbers / order statistics online or offline | **BIT / ordered tree + compression** | Offline compression if all keys known; otherwise use a dynamic ordered rank structure | O(n log n) typical | [Advanced DSA](../05_advanced_interview_preparation/01_advanced_dsa/) · [Sorting](../02_core_problem_solving_patterns/01_sorting/) | 315, 327 | Use strict vs inclusive rank carefully; preserve duplicate counts; new arbitrary keys may invalidate fixed compression. |

### 12. Mathematics and design patterns

| Priority | Clue / problem signal | Technique | Required condition / invariant | Time complexity | Repository folder | LeetCode | Common trap |
|---|---|---|---|---|---|---|---|
| E | GCD, LCM, divisibility | **Euclidean algorithm** | Integer arguments; LCM computed via gcd | O(log min(a,b)) for positive inputs | [Math](../05_advanced_interview_preparation/02_math_and_number_theory/) | 1979, 1071 | Divide before multiply; handle zero; avoid overflow in fixed-width languages. |
| E | Primes in bounded range | **Sieve of Eratosthenes** | Maximum value manageable in memory | O(n log log n) | [Math](../05_advanced_interview_preparation/02_math_and_number_theory/) | 204 | Start marking from p²; n may mean strictly less than n. |
| H | Prime factors, divisor counts of one number | **Trial division / factorization** | Integer input; sqrt(n) work feasible | O(sqrt(n)) worst | [Math](../05_advanced_interview_preparation/02_math_and_number_theory/) | 2521, 263 | After loop, leftover >1 is prime; repeated factors matter. |
| E | Large exponent, modular exponentiation | **Binary exponentiation** | Associative multiplication; integer exponent | O(log exponent) | [Math](../05_advanced_interview_preparation/02_math_and_number_theory/) · [Recursion](../01_foundations/05_recursion/) | 50, 1922 | Negative exponent needs reciprocal for LC 50; modular multiplication differs. |
| H | nCr mod prime, combinatorial counts | **Factorials + modular inverse / Pascal DP** | Inverse exists only when denominator coprime to modulus; factorial method often n<p | O(n) factorial/inverse factorial setup under stated prime conditions, O(1) query; Pascal O(n²) table | [Math](../05_advanced_interview_preparation/02_math_and_number_theory/) · [DP](../04_advanced_problem_solving_patterns/06_dynamic_programming/) | 62, 2514 | Check invertibility; Pascal addition works modulo composite moduli too. |
| H | Count pairs with a ratio or normalized slope | **GCD-normalized signature** | Equivalent ratios normalized consistently | O(n² log C) for all slopes | [Math](../05_advanced_interview_preparation/02_math_and_number_theory/) · [Hashing](../01_foundations/04_hashing/) | 149 | Handle vertical lines, zero denominator, duplicates and sign. |
| E | O(1) get/put with recency eviction | **Hash map + doubly linked list** | Recency order changes on access | O(1) expected per op | [Design](../05_advanced_interview_preparation/03_design_problems/) · [Linked list](../03_data_structures/01_linked_list/) · [Hashing](../01_foundations/04_hashing/) | 146 | Map stores node; eviction removes key; update recency on get and put. |
| H | O(1) LFU with LRU tie-breaking | **Frequency buckets + hash maps + doubly linked lists** | Track minimum frequency and per-frequency recency | O(1) expected per op | [Design](../05_advanced_interview_preparation/03_design_problems/) · [Hashing](../01_foundations/04_hashing/) · [Linked list](../03_data_structures/01_linked_list/) | 460 | Update min frequency when its bucket empties; reset on insertion. |
| E | Insert, remove, random in average O(1) | **Array + index map + swap-delete** | Random uniform index; unique values for simple map | O(1) expected/amortized per op | [Design](../05_advanced_interview_preparation/03_design_problems/) · [Hashing](../01_foundations/04_hashing/) · [Arrays](../01_foundations/02_arrays/) | 380, 381 | Update moved item's index; duplicates require sets of indices. |
| H | Streaming min/max stack or frequency stack | **Auxiliary stack / frequency buckets** | Need auxiliary invariant after each operation | O(1) per op typical (hash expected) | [Design](../05_advanced_interview_preparation/03_design_problems/) · [Stack](../03_data_structures/02_stack_monotonic_stack/) | 155, 895 | Handle duplicate minima and frequency ties by recency. |
| H | Time-window hits, recent calls, rate limiter | **Deque / fixed buckets / token bucket** | Monotone timestamps for simple deque; policy defines acceptance | O(1) amortized for deque updates | [Design](../05_advanced_interview_preparation/03_design_problems/) · [Queue/deque](../03_data_structures/03_queue_deque/) | 933, 362 | Window inclusivity, out-of-order timestamps and concurrency are distinct concerns. |
| H | Time-indexed retrieval or snapshots | **Hash map + sorted history + binary search** | Writes append in timestamp/version order or maintain ordered data | O(log(t+1)) query for t records of that key/index; amortized O(1) ordered append | [Design](../05_advanced_interview_preparation/03_design_problems/) · [Binary search](../02_core_problem_solving_patterns/05_binary_search/) · [Hashing](../01_foundations/04_hashing/) | 981, 1146 | Return latest version <= query; missing key/version behavior. |

---

## 13. Pattern differentiation: choose between competing techniques

### 13.1 Subarray, substring, subsequence, subset

| Structure | Meaning | Typical techniques |
|---|---|---|
| Subarray / substring | Contiguous elements / characters | Sliding window, prefix sum, Kadane, monotonic deque, string matching |
| Subsequence | Original order preserved, gaps allowed | Two pointers, LIS, LCS, sequence DP |
| Subset | Selection; relative order usually irrelevant | Backtracking, bitmask, knapsack, meet in the middle |
| Permutation | Rearrangement; order matters | Backtracking, next permutation, sorting, bitmask DP |

**Subarray decision table:**

| Exact objective | Candidate | Why / when |
|---|---|---|
| Aggregate of every segment of length k | Fixed-size sliding window | Remove one element and add one element per step when aggregate supports it. |
| Longest valid segment | Variable sliding window | A valid boundary can move monotonically; extending right cannot repair a violation without shrinking. |
| Shortest segment meeting a required condition | Variable sliding window | Shrink while feasible; for sum thresholds this generally requires nonnegative numbers. |
| Count segments with exact sum K | Prefix sum + frequency map | Prefix differences identify matches even with negative values. |
| Longest segment with exact sum K | Prefix sum + earliest index | Earliest matching prefix gives longest length. |
| Count exactly K distinct values | Difference of two atMost counts | The atMost count is efficiently computable using a monotone boundary. |
| Maximum sum among all contiguous segments | Kadane | Best sum ending at current index extends previous best or starts anew. |
| Shortest sum >= K with arbitrary signed values | Prefix sum + monotonic deque | Ordinary sum window loses monotonicity; dominated prefixes can be discarded. |
| Many queries for static segment sums | Prefix sum | Preprocess once, answer each query in constant time. |
| Maximum/minimum in each window | Monotonic deque | Maintains candidates and removes expired elements. |

### 13.2 Two pointers vs sliding window vs prefix sum

| Question to ask | Two pointers | Sliding window | Prefix sum |
|---|---|---|---|
| What do pointers represent? | Candidates or read/write positions | Boundaries of a contiguous active segment | Boundaries represented by cumulative values |
| Primary requirement | Safe discard/movement invariant | Monotone boundary and maintainable window | Aggregate supports prefix difference or matching |
| Sorted input needed? | Often for opposite-end sum search, not always | No | No |
| Negative values allowed? | Yes if movement invariant still holds | Yes for many frequency windows; not arbitrary sum windows | Yes for sums |
| Typical result | Pair, partition, subsequence | Best/count valid contiguous segments | Range aggregate or exact-sum segment |

### 13.3 Graph search selection

| Edge/cost structure | Preferred starting technique | Key check |
|---|---|---|
| Reachability or components only | DFS/BFS | Directedness and visited state |
| All edge costs identical and positive | BFS | Each edge advances one distance layer |
| Multiple equally distant starting sources | Multi-source BFS | Initialize all sources together |
| Costs exactly 0 or 1 | 0-1 BFS | Use deque and relax distances |
| Arbitrary nonnegative additive weights | Dijkstra | Minimum-distance priority queue; skip stale entries |
| Negative edges, unrestricted path length | Bellman–Ford | Check reachable negative cycles |
| Path may use at most K edges | Layered Bellman–Ford / state-expanded search | Edge count belongs in the state |
| DAG with weighted edges, including negative ones | Topological DP | Acyclic transitions; process dependency order |
| Small graph, many source-destination pairs | Floyd–Warshall | Cubic time and quadratic space must fit |
| Minimum total cost to connect every vertex | MST | Undirected weighted graph; objective differs from shortest path |
| Repeated connectivity merges | DSU | General shortest paths and deletions are not supported |
| Extra resources, keys, masks | State-space search | Cost structure chooses BFS, 0-1 BFS, Dijkstra or DP |

**Example:** A grid is not automatically a BFS problem. Unit-cost moves imply BFS; weighted moves may require Dijkstra; right/down-only moves often allow DP; minimum walls removed can imply 0-1 BFS.

### 13.4 Greedy vs DP vs backtracking

| Signal | Greedy | Dynamic programming | Backtracking |
|---|---|---|---|
| What is needed? | One globally optimal solution | Optimum, count or feasibility | Enumerate solutions or explore difficult constraints |
| Core condition | A local choice is provably safe | Repeated subproblems and sufficient state | Choices can be explored and undone |
| Proof approach | Exchange argument, stays-ahead, cut property | Induction over states / optimal substructure | Exhaustiveness and sound pruning |
| Typical complexity | Often O(n) or O(n log n) | States × transition cost | Exponential / output-sensitive |
| Example | Unweighted interval scheduling (435) | Weighted job scheduling (1235) | Combination Sum (39) |

Do not select greedy just because a question says minimum or maximum. For example, with coin values [1,3,4] and target 6, choosing the largest coin first uses 4+1+1, whereas 3+3 is optimal. Standard coin change therefore needs DP unless the denomination system has a proven greedy property.

### 13.5 Heap vs sorting vs quickselect vs ordered structures

| Requirement | Choose | Complexity |
|---|---|---|
| All elements in sorted order | Sort | O(n log n) comparison sorting |
| Only kth element in a mutable batch | Quickselect | Expected O(n), worst O(n²) |
| Keep top k from a stream | Bounded heap | O(log(k+1)) per item, O(k) space |
| Repeated access to next min/max | Heap | O(log n) update, O(1) peek |
| Need sorted top k output | Heap then sort k, or full sort | O(n log(k+1)+k log k) typical |
| Dynamic predecessor/successor or rank | Ordered set/tree, BIT if ranks compressible | O(log n) with suitable structure |
| Small discrete value range | Counting / buckets | O(n+R) when appropriate |

Python 3.10–3.13 public `heapq` APIs are min-heap based; negate numeric priorities for portable max-heaps. Python 3.14+ provides public `heapify_max`, `heappush_max`, `heappop_max`, `heappushpop_max` and `heapreplace_max` ([official docs](https://docs.python.org/3/library/heapq.html)). `bisect` finds an index in O(log n), but inserting into a normal list is O(n). Do not claim balanced-tree complexity for a sorted Python list.

### 13.6 Static vs dynamic range operations

| Query/update model | Best starting point | Typical cost |
|---|---|---|
| Static range sum | Prefix sum | O(n) build, O(1) query |
| Offline range increments, then final values | Difference array | O(n+q) total |
| Point updates and range sums/counts | Fenwick tree | O(log n) update/query |
| Point updates and general associative aggregates | Segment tree | O(log n) update/query |
| Interleaved range updates and range aggregates | Lazy segment tree | O(log n) typical per operation |
| Static idempotent range queries (min/max/GCD) | Sparse table | O(n log n) build, O(1) query |
| Offline nontrivial range queries with cheap add/remove | Mo's algorithm | About O((n+q)sqrt(n)) pointer moves |

### 13.7 Binary search on an index vs on the answer

- **On index:** input is sorted, or there is a monotone property across positions; use it to find a value or boundary.
- **On answer:** the answer itself is numeric/ordered, and a feasibility predicate can divide the candidate domain into true and false regions. The original input does not have to be sorted.
- For first true on a **closed interval** containing at least one true value: use lower midpoint, `hi = mid` when true and `lo = mid + 1` otherwise.
- For last true on a **closed interval** containing at least one true value: use upper midpoint, `lo = mid` when true and `hi = mid - 1` otherwise.
- For a half-open lower-bound template or a boundary-sentinel template, different updates are valid. Never mix them.
- If feasibility is not guaranteed, explicitly check the boundary or return a sentinel. Floating-point binary search needs an error tolerance or a bounded iteration count, not integer termination rules.

## 14. Constraint guide (Python-oriented)

For operation-level costs, version caveats and auxiliary-space conventions, see [Python complexity reference](Python_Complexity_Reference.md). For executable verification, use the [testing standard](DSA_Testing_Standard.md).

These are rough starting points, not fixed limits. Operations differ in cost; Python nested loops, allocations, large integers, string slicing, recursion and dictionaries can change what fits. Multiply by the number of test cases and consider memory separately.

| Input scale | Start by considering | Approximate work at listed upper size |
|---|---|---|
| n <= 10 | O(n!) enumeration, backtracking | 10! = 3.6 million permutations before per-output cost |
| n <= 15–20 | O(2^n), O(n·2^n) bitmask | 2^20 ~ 1.05 million states; n·2^n ~ 21 million transitions |
| n around 30–40 | Meet in the middle | 2^20 ~ 1.05 million half states at n=40 |
| n <= 50–100 | O(n³); O(n⁴) only at small sizes | 100³ = 1 million; 100⁴ = 100 million |
| n <= 500 | O(n²); optimized O(n³) only with sufficient time | 500³ = 125 million, often too much in Python |
| n <= 1,000 | O(n²) | 1 million |
| n <= 5,000 | O(n log n) preferred; O(n²) if allowed | 25 million quadratic iterations |
| n <= 100,000 | O(n log n), O(n) | ~1.7 million for n log2 n |
| n <= 1,000,000 | O(n) or efficient O(n log n) depending on limits | 1 million linear iterations |
| Numeric value up to 10^9 | O(log value), O(sqrt(value)), O(1) per value | sqrt(10^9) ~ 31,623 |
| Numeric value up to 10^18 | O(log value), O(1) fixed-word operations | log2(10^18) ~ 60; sqrt is 1 billion |

### Other constraints that matter

| Constraint clue | Implication |
|---|---|
| Grid n×m | Count total cells, not just max(n,m). |
| Graph V vertices, E edges | Adjacency list O(V+E) memory; adjacency matrix O(V²). |
| n small but target/capacity huge | O(nW) knapsack may fail; consider sparse states or meet in the middle. |
| n large but alphabet small | Count arrays, masks, bucket techniques may help. |
| Many range queries | Preprocess; compare total cost over all queries and updates. |
| Values huge but only order matters | Coordinate compression. |
| Return every combination | Output size itself may impose exponential time and space. |
| Modulo 10^9+7 | Apply modulo during counting; division may need modular inverse. |
| Streaming or online input | Offline sorting/preprocessing may be impossible; consider heaps or online structures. |
| Very deep tree or graph | Python recursion may exceed stack limits; iterative traversal is often safer. |

## 15. Combined patterns: when one technique is not enough

| Problem signal | Combination | Practice (LC) | Core reasoning |
|---|---|---|---|
| Triplets with target and no duplicates | Sorting + two pointers | 15 | Sort makes pair sum monotone for each fixed element. |
| Minimize largest allocated segment sum | Binary search + greedy feasibility | 410 | For nonnegative input, test if capacity allows at most k groups. |
| Kth smallest pair distance | Sorting + binary search + two pointers | 719 | Count pairs within candidate distance using a moving boundary. |
| Shortest subarray with signed values | Prefix sum + monotonic deque | 862 | Keep only prefix candidates that may yield a better future answer. |
| Most frequent k words | Hash map + heap | 692 | Separate frequency collection from rank selection; handle lexical ties. |
| Median of sliding window | Two heaps + lazy deletion | 480 | Maintain halves while expiring arbitrary old values. |
| Dynamic connectivity / accounts | Hash map + DSU | 721 | Convert external labels into unionable nodes. |
| Reach target while removing limited obstacles | BFS + resource-state encoding | 1293 | Identical positions with different remaining budgets are different states. |
| Minimum cost with limited number of edges | Bellman–Ford + layered DP | 787 | Layer tracks number of allowed edges. |
| Minimax path on a grid | Dijkstra with max relaxation, or binary search + reachability | 1631 | Minimize maximum edge difference instead of sum. |
| Search many words in a grid | Trie + backtracking | 212 | Prune dictionary prefixes while exploring cell paths. |
| Count paths summing to K in a tree | DFS + prefix-frequency map | 437 | Maintain only prefixes on the current ancestor chain. |
| Maximum profit with weighted jobs | Sorting + binary search + DP | 1235 | Find predecessor/successor job compatible with current choice. |
| Count valid sequences in a DAG | Topological sort + DP | 2328 | Evaluate each state after its dependencies. |
| Count smaller values to the right | Coordinate compression + Fenwick / merge sort | 315 | Convert values to ranks or count cross-half order. |
| Maximum XOR under query constraint | Sorting + offline queries + bitwise trie | 1707 | Insert only eligible values before each query. |
| Prefix segmentation by dictionary | Trie + DP | 139 | DP chooses valid ending boundaries; trie avoids redundant lookups. |
| Kth element from multiple sorted lists | Heap + pointer advancement | 378 | Each source exposes only its next smallest candidate. |
| Track recency and fast key access | Hash map + doubly linked list | 146 | Map locates nodes; list maintains recency. |
| Lexicographically smallest route using each edge | Sorted adjacency + Hierholzer | 332 | Build Eulerian trail while consuming edges in appropriate order. |

## 16. Decision flow when you are stuck

Use the following in order. These are investigation steps, not mutually exclusive branches.

1. **Restate the objective**: What exactly must be returned? Length, count, existence, indices, path, sequence, or optimum?
2. **Write a brute-force idea** and its complexity. Identify which loops, states or queries repeat work.
3. **Check constraints**: What is the largest realistic time and memory complexity? Does an output-size lower bound apply?
4. **Look for structure**: sorted order, contiguity, a bounded value range, graph relationships, overlapping subproblems, small subset state, or repeated queries.
5. **Check if sorting is legal**: Does reordering destroy the answer? If original indices matter, retain them; for streaming input, sorting may not be possible.
6. **Can lookup or preprocessing remove repeated work?** Hashing, prefix sums, frequency arrays, or cached states.
7. **Can I discard candidates permanently?** Two pointers, monotonic stack/deque, greedy, or binary search; state the invariant that makes discarding safe.
8. **Is there an ordered feasible boundary?** Prove monotonicity, then consider binary search on answer.
9. **Is the problem a graph in disguise?** Define nodes, edges, weights and full state. Choose search based on the cost model.
10. **Do subproblems overlap?** Define the smallest sufficient DP state, transition and base cases; check the number of states.
11. **Must all possibilities be explored or returned?** Backtracking, bitmask enumeration or meet in the middle; apply only safe pruning.
12. **Can a local choice be proven safe?** Try an exchange argument or counterexample before committing to greedy.
13. **Combine techniques if needed**: e.g., prefix + deque, binary search + greedy, or graph + bitmask.
14. **Prove correctness and test edge cases** before optimization. Explain why the invariant/recurrence covers all valid answers.

### Mini walkthroughs

| Problem | First tempting approach | Actual reasoning |
|---|---|---|
| LC 560: Subarray Sum Equals K | Sliding window | Negative numbers break monotone sum boundaries; count previous prefixes equal to current-K. |
| LC 875: Koko Eating Bananas | Simulate all speeds | Feasible speed is monotone: once a speed works, higher speeds work. Binary search first feasible. |
| LC 1293: Shortest Path in a Grid with Obstacles Elimination | BFS with cell-only visited | State must include remaining eliminations; BFS gives minimum unit-cost moves. |
| LC 1235: Maximum Profit in Job Scheduling | Earliest finish greedy | Jobs have different rewards. Sort, binary-search compatible jobs, and compute take/skip DP. |
| LC 239: Sliding Window Maximum | Recompute max at every step | Deque stores only undominated, unexpired candidates; each index enters and leaves at most once. |
| LC 315: Count of Smaller Numbers After Self | Nested loops | Count rank frequencies from right to left using Fenwick + compression, or count cross-half inversions via merge sort. |

## 17. Python implementation traps to remember

| Trap | Safe habit |
|---|---|
| `list.pop(0)` costs O(n) | Use `collections.deque.popleft()` for queues. |
| `x in some_list` costs O(n) | Use a set/dict for repeated hashable membership tests. |
| `[[0]*m]*n` aliases rows | Use `[[0]*m for _ in range(n)]`. |
| Appending `path` in backtracking | Append a snapshot: `path.copy()` or `path[:]`. |
| Slicing in every recursive call | Pass index ranges where possible; slicing copies elements. |
| Deep recursion | Consider an iterative stack; changing recursion limit alone does not guarantee safety. |
| Heap entries tie on priority and compare non-orderable objects | Add an explicit comparable tie-breaker if necessary. |
| Missing initial prefix entry | Counting uses `{0: 1}`; longest length often uses `{0: -1}`. |
| Repeated string concatenation inside loops | Accumulate pieces and `''.join(pieces)` when appropriate. |
| Using `bisect` as a balanced tree | Search is O(log n); insertion into a list is O(n). |
| Updating DP in place blindly | Prove the update order preserves old states where required. |
| Fixed-size integer assumptions | Python ints have arbitrary precision; bit complexity can grow and negatives behave as infinite sign extension. |
| Modulo arithmetic on division | Multiply by a valid modular inverse, if one exists; not ordinary `//`. |
| Mutating input without considering requirements | Clarify whether in-place modifications are allowed or make a copy. |
| Marking BFS visited too late | For ordinary unweighted BFS, mark on enqueue; weighted relaxation algorithms use distances instead. |
| Forgetting disconnected components | Start traversal from every still-unvisited node if the objective is graph-wide. |

## 18. Final interview checklist

Record results and revisit errors using the [practice tracker](PRACTICE_TRACKER.md).

Before writing code:

- [ ] I can state the brute-force solution and bottleneck.
- [ ] I know the required condition/invariant for my chosen technique.
- [ ] I know the complexity in terms of all relevant inputs (including queries, state size, output and edge count).
- [ ] I know whether I can sort or mutate the input.
- [ ] I can describe the state/recurrence for DP or state-space search.
- [ ] I know which values or indices belong in the data structure.

Before submitting:

- [ ] Test empty input if permitted, single element, duplicates, all equal, zero and negative values if allowed.
- [ ] Test smallest/largest valid k, impossible answers, and exact boundary equality.
- [ ] Test disconnected/cyclic graphs, skewed trees, or degenerate grids when relevant.
- [ ] Check off-by-one, strict vs non-strict comparisons, base cases and loop termination.
- [ ] Explain correctness, time and auxiliary space; distinguish expected, worst-case and amortized costs.
- [ ] Compare the optimized solution with brute force on small randomized inputs when practical.

## Repository navigation reference

- [Complexity](../01_foundations/01_time_and_space_complexity/)
- [Arrays](../01_foundations/02_arrays/)
- [Strings](../01_foundations/03_strings/)
- [Hashing](../01_foundations/04_hashing/)
- [Recursion](../01_foundations/05_recursion/)
- [Sorting](../02_core_problem_solving_patterns/01_sorting/)
- [Two pointers](../02_core_problem_solving_patterns/02_two_pointers/)
- [Sliding window](../02_core_problem_solving_patterns/03_sliding_window/)
- [Prefix/difference](../02_core_problem_solving_patterns/04_prefix_sum_difference_array/)
- [Binary search](../02_core_problem_solving_patterns/05_binary_search/)
- [Linked list](../03_data_structures/01_linked_list/)
- [Stack](../03_data_structures/02_stack_monotonic_stack/)
- [Queue/deque](../03_data_structures/03_queue_deque/)
- [Tree/BST](../03_data_structures/04_binary_tree_bst/)
- [Heap](../03_data_structures/05_heap_priority_queue/)
- [Backtracking](../04_advanced_problem_solving_patterns/01_backtracking/)
- [Bit manipulation](../04_advanced_problem_solving_patterns/02_bit_manipulation/)
- [Trie](../04_advanced_problem_solving_patterns/03_trie/)
- [Greedy/intervals](../04_advanced_problem_solving_patterns/04_greedy_intervals/)
- [Graphs](../04_advanced_problem_solving_patterns/05_graphs/)
- [DP](../04_advanced_problem_solving_patterns/06_dynamic_programming/)
- [Advanced DSA](../05_advanced_interview_preparation/01_advanced_dsa/)
- [Math](../05_advanced_interview_preparation/02_math_and_number_theory/)
- [Design](../05_advanced_interview_preparation/03_design_problems/)

---

**Final rule:** Recognize clues, verify conditions, estimate complexity, prove the invariant, then implement. A pattern is a hypothesis, not a proof.
