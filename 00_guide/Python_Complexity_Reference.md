# Python DSA complexity reference

Baseline: Python 3.10+, conventional CPython unless stated. These bounds assume bounded-cost key comparisons, hashes and arithmetic; large integers, custom equality/hash functions, long strings and user callbacks can add substantial cost. Other interpreters may implement details differently.

## Core operations

| Structure / operation | Time | Notes |
|---|---|---|
| list index / assignment | O(1) | Valid index; not slice assignment. |
| list append | O(1) amortized | Occasional resize O(n). |
| list pop at end | O(1) amortized | Resizing may occur. |
| list insert/delete at index i | O(n-i) plus resize where relevant | Front operations O(n); use deque for FIFO. |
| list membership / index | O(n) worst | Equality cost matters. |
| list slice of k elements / copy | O(k) | Shallow; copying all n is O(n). |
| list concatenate | O(n+m) | Creates new list. |
| tuple index / slice | O(1) / O(k) typical | Immutable; a full slice may be reused. |
| dict/set lookup, insertion, deletion | Expected O(1); insertion amortized | Worst-case O(n) with collisions; stable hash/equality required. |
| dict/set iteration | Typically O(n), may depend on allocated table size | n live entries; sparse tables can cost extra. |
| set union / intersection | Expected O(n+m) / O(min(n,m)) for sets | Hashing/comparison assumptions; other iterable types differ. |
| deque append/pop at either end | O(1) | Middle indexing/removal O(n). |
| heapify | O(n) | Bottom-up heap construction. |
| heap push/pop | O(log n) | O(1) peek; arbitrary lookup O(n). |
| bisect search | O(log n) comparisons | Insertion into list O(n); key/comparison cost separate. |
| sorted / list.sort | O(n log n) worst | Adaptive stable sort; extra memory up to O(n); sorted makes a new list. |
| str length/index | O(1) typical | Slices of k characters typically O(k). |
| str join | O(total output length + number of pieces) | Avoid repeated concatenation that can become quadratic. |
| str hashing | O(length) initially, cached for CPython strings | Custom keys and repeated new strings may cost more. |
| range construction | O(1) objects under fixed-word assumption | Iteration O(number of produced values). |

## Algorithm costs and memory

| Pattern | Time | Auxiliary space / caveat |
|---|---|---|
| Two pointers on sorted data | O(n) pair scan | O(1) scan; sorting separate. |
| Sliding window | O(n) with amortized constant updates | O(distinct active keys) or fixed alphabet; monotonic boundary required. |
| Prefix sums | O(n) build, O(1) query | O(n); matrix O(rc). |
| Binary search | O(log n) comparisons | O(1) iterative; answer search multiplies by feasibility cost. |
| BFS/DFS adjacency list | O(V+E) | O(V) visited/frontier; adjacency storage separate. |
| Lazy-heap Dijkstra | O(V+E log(E+1)) | Up to O(E+V) auxiliary including heap; nonnegative additive costs. |
| Knapsack | O(nW) standard one capacity | O(W) compressed; pseudo-polynomial. |
| Subset enumeration | O(n·2^n) materialized output | Exponential output; streaming may reduce retained memory. |
| Recursive traversal | Depends on calls | O(depth) call stack, plus per-frame state. |

## Python versions and traps

Python 3.10–3.13: public heapq is min-heap based; negate numeric keys for max priority. Python 3.14+ includes public max-heap operations. Label version-specific code. A sorted list is not a balanced tree; use an appropriate structure or coordinate-compressed Fenwick tree if the domain is known. Python ints grow in size, so bit operations, multiplication, division and exponentiation are not universally constant-time. CPython recursion limits and actual available stack/memory differ; iterative traversal avoids unnecessary recursion risk.

## Reporting template

State input variables; give preprocessing + operation/query costs; distinguish expected, amortized and worst-case; report auxiliary memory separately from input and returned output; include recursion, copies and retained state. For multiple test cases sum their actual work. Benchmark only to compare measured implementations under stated conditions, never to replace asymptotic reasoning.

References: [Python heapq](https://docs.python.org/3/library/heapq.html), [bisect](https://docs.python.org/3/library/bisect.html), [collections](https://docs.python.org/3/library/collections.html), [Python time complexity notes](https://wiki.python.org/moin/TimeComplexity). See [pattern guide](pattern_cheatsheet_guide.md) and [testing standard](DSA_Testing_Standard.md).
