# Python DSA Complexity Reference

A compact technical reference for Python operations and algorithm analysis, covering the repository's 24 chapters. See [the pattern guide](pattern_cheatsheet_guide.md) for problem signals, invariants and examples.

**Baseline:** Python 3.10+, CPython unless otherwise noted. Bounds are asymptotic estimates for the stated implementation, not runtime guarantees. Assume constant-cost comparisons, hashes, arithmetic and random access unless stated. Large integers, long keys, custom methods, callback work, sparse hash tables and allocations may increase cost.

**Space convention:** Auxiliary space is peak extra working memory excluding input and returned output unless explicitly labelled result or stored. Tables distinguish persistent data-structure storage and temporary resizing costs where useful. Bounds count references/objects or fixed-size words, not exact bytes.

**Notation:** n,m,N = input lengths or total items as stated; k = requested count/window size; u = distinct keys; A = allocated/visited hash-table slots; S = states or output size as specified; T = transition count/work; V,E = vertices/edges; r,c = grid dimensions; h,w = height/width; L = word length; D = dictionary characters; B = bit width; R = key/search range; W = integer capacity; q = queries; alpha = inverse Ackermann function. O(1) with a fixed-word assumption does not mean arbitrary-size Python arithmetic is constant-time.

## Complexity terminology

| Term | Meaning | Example |
|---|---|---|
| Best case | Minimum cost over inputs of the same size | Successful first-element linear search O(1) |
| Worst case | Upper bound over inputs of the same size | Linear search O(n) |
| Average case | Expected cost under a specified input distribution | Random permutation assumptions in sorting |
| Expected | Expectation over input distribution or algorithm randomness as specified | Randomized quickselect expected O(n) for any fixed input |
| Amortized | Average cost per operation over a sequence, without assuming random inputs | List append O(1) amortized despite occasional O(n) resize |
| Big-O / Omega / Theta | Asymptotic upper / lower / tight bound | Exact linear growth Theta(n) is also O(n²) |
| Output-sensitive | Cost expressed using size of produced results | Materialized subsets require Theta(n·2^n) element references |
| Pseudo-polynomial | Polynomial in numeric value, not its bit length | Capacity DP O(nW) |

## Loop and recurrence analysis

| Code or recurrence | Work |
|---|---|
| One loop over n items | O(n) with constant body |
| Independent nested loops n and m | O(nm) |
| Inner loop runs 0..i-1 | O(n²), sum of first n integers |
| Repeated halving/doubling | O(log n) iterations |
| Inner loop halves from n for each outer iteration | O(n log n) |
| Monotone pointer shared across outer iterations | O(n) total pointer moves if it never retreats |
| T(n)=T(n-1)+O(1) | O(n) |
| T(n)=T(n-1)+O(n) | O(n²) |
| T(n)=T(n/2)+O(1) | O(log n) |
| T(n)=2T(n/2)+O(1) | O(n) |
| T(n)=2T(n/2)+O(n) | O(n log n) |
| T(n)=T(n/2)+O(n) | O(n) |
| T(n)=2T(n-1)+O(1) | O(2^n) |

For the standard Master theorem, T(n)=aT(n/b)+f(n), a≥1 and b>1. Compare f(n) with n^(log_b a): polynomially smaller gives Theta(n^(log_b a)); equal order gives Theta(n^(log_b a) log n); polynomially larger gives Theta(f(n)) when the required regularity condition holds. This simplified theorem does not cover all recurrences; use expansion, substitution or a recursion tree for other cases.

## Lists and tuples

| Operation / algorithm | Time | Space | Conditions and notes |
|---|---|---|---|
| List len, index, assignment | O(1) | O(1) | Valid index, no slice |
| List append | O(1) amortized, O(n) worst | O(n) transient worst on resize | Dynamic allocation, retained list grows |
| List pop at end | O(1) amortized | O(n) transient worst on resize | Usually constant, shrinking can reallocate |
| List insert at i | O(n-i+1) shifting, O(n) worst | O(n) transient worst | Resize may dominate |
| List delete at i / pop(i) | O(n-i) shifting, O(n) worst | O(n) transient worst | Front deletion shifts suffix |
| List remove(x) | O(n) worst | O(n) transient worst on resize | Search then shift |
| List membership / index | O(n) worst | O(1) | Equality cost separate |
| List count | O(n) | O(1) | Scans all elements |
| List extend by k values | O(k) amortized, O(n+k) worst for sized input | O(n+k) transient worst | Iterator production cost separate |
| List slice of k elements | O(k) | O(k) result | Copies references |
| List slice assignment | O(n+k) worst | O(n+k) worst | General replacement can resize and shift |
| List copy | O(n) | O(n) result | Shallow |
| List concatenation | O(n+m) | O(n+m) result | New list |
| List repetition k times | O(nk) | O(nk) result | Nested references are shared |
| List reverse in place | O(n) | O(1) | No extra reversed list |
| List clear | O(n) | O(1) excluding destructor effects | Releases references |
| List iteration | O(n) | O(1) | Iterator only |
| Tuple length / index | O(1) | O(1) | Immutable container |
| Tuple membership / index / count | O(n) worst | O(1) | Equality cost separate |
| Tuple slice of k elements | O(k) typical | O(k) result | Full slice can reuse original |
| Tuple concatenation | O(n+m) | O(n+m) result | Nonempty operands, reuse possible for empty |
| Tuple hashing | O(n) per hash | O(1) excluding element hash cost | All elements must be hashable |
| Tuple from iterable | O(n) | O(n) result | Existing exact tuple may be reused |

## Dictionaries, sets and collections

| Operation / algorithm | Time | Space | Conditions and notes |
|---|---|---|---|
| dict length | O(1) | O(1) | Number of live entries |
| dict lookup / get / membership | Expected O(1), worst O(n) | O(1) | Bounded hash and equality costs |
| dict insert / update one key | Expected amortized O(1), worst O(n) | O(n) transient worst | Resizing and collisions |
| dict delete / pop(key) | Expected O(1), worst O(n) | O(1) typical | Hash and equality costs separate |
| dict popitem | O(1) amortized typical | O(1) | LIFO on modern Python, may scan deleted slots |
| dict setdefault | Expected amortized O(1), worst O(n) | O(n) transient worst | Default evaluated before call |
| dict keys / values / items views | O(1) | O(1) | Live views, not copies |
| dict iteration | O(A) | O(1) | A is number of entry slots visited, typically O(n) |
| dict copy | O(A) typical | O(n) to O(A) result | Sparse tables may increase cost |
| dict update from m entries | Expected amortized O(m), collisions can worsen | O(n+m) transient worst | New keys may resize table |
| dict construction from n pairs | Expected O(n), worst O(n²) | O(n) result | Duplicates may reduce storage |
| set length | O(1) | O(1) | Live entries |
| set membership | Expected O(1), worst O(n) | O(1) | Hashable key |
| set add | Expected amortized O(1), worst O(n) | O(n) transient worst | Can resize |
| set remove / discard | Expected O(1), worst O(n) | O(1) typical | Missing-key behavior differs |
| set iteration | O(A) | O(1) | Allocated slot count A can exceed live entries |
| set construction | Expected O(n), worst O(n²) | O(u) retained | u distinct keys, table capacity may vary |
| set union | Expected O(n+m) | O(n+m) result | Ordinary dense sets |
| set intersection | Expected O(min(n,m)) | O(min(n,m)) result | Dense sets; sparse scans and collisions can worsen |
| set difference a-b | Expected O(n) | O(n) result | Dense sets, n=len(a) |
| set difference_update | Expected O(m) typical | Implementation-dependent temporary space | May use alternative strategy for very large/sparse b |
| set symmetric difference | Expected O(n+m) | O(n+m) result | Dense sets |
| set subset / superset | Expected O(smaller candidate size) after size check | O(1) typical | Compare membership, may stop early |
| Counter from n values | Expected O(n) | O(u) retained | u distinct values |
| Counter most_common(k) | O(u log(k+1)) for 1≤k≤u | O(k) plus result | All entries sorted when k omitted, O(u log u) |
| defaultdict lookup/insert | Expected amortized O(1) typical | Factory-dependent | Missing-key factory cost additional |
| OrderedDict move_to_end | Expected O(1) | O(1) | Reorders existing key |
| OrderedDict popitem | Expected O(1) | O(1) | Evict either end |
| deque append / appendleft | O(1) | O(1) extra per element | Block-based storage |
| deque pop / popleft | O(1) | O(1) | Either end |
| deque index i | O(1+min(i,n-1-i)) | O(1) | Normalize negative index first |
| deque membership / remove | O(n) | O(1) typical | Scan, middle movement for removal |
| deque rotate(k) | O(min(r,n-r)) for r=k mod n, plus O(1) | O(1) typical | Nonempty deque, bounded-size k |
| deque extend / extendleft | O(k) | O(k) retained growth | extendleft reverses iteration order |
| deque reverse | O(n) | O(1) | In place |
| deque construction | O(n) | O(n) result | Consumes iterable |

## Strings, bytes and Python built-ins

| Operation / algorithm | Time | Space | Conditions and notes |
|---|---|---|---|
| str length / index | O(1) | O(1) | CPython Unicode representation |
| str slice k characters | O(k) typical | O(k) result | Full slice may reuse original |
| str concatenation | O(n+m) general | O(n+m) result | Special interpreter optimizations not guaranteed |
| Repeated concatenation of n pieces | O(total prefix lengths) worst | O(final length) peak typical | Use join for predictable linear construction |
| str repetition k times | O(nk) | O(nk) result | Output length |
| str join | O(S+p) | O(S) result, O(p) possible temporary references | S total characters, p pieces |
| str hashing | O(n) first hash, O(1) cached | O(1) | Exact CPython str object |
| str equality / ordering | O(min(n,m)+1) worst | O(1) typical | May short-circuit |
| str startswith / endswith | O(k) worst | O(1) | Single length-k prefix/suffix |
| str find / in / count substring | O(nm) conservative worst bound | Implementation-dependent | CPython uses optimized search; n text, m pattern |
| str replace | O(search work+S) typical formulation | O(S) result plus temporary storage | S output length, match count and pattern matter |
| str split / rsplit | O(n) for whitespace or fixed-length separator | O(n+p) result | Multi-character search cost and p pieces matter |
| str strip / lstrip / rstrip | O(n) for fixed character set | O(n) result worst | Variable strip set adds membership cost |
| str lower / upper / casefold | O(n+S) | O(S) result | Unicode can expand characters |
| str encode / bytes decode | O(n+S) for common linear codecs | O(S) result | Codec/error handler dependent |
| bytes / bytearray indexing | O(1) | O(1) | bytearray is mutable |
| min / max | O(n) | O(1) | Comparison and key-function costs separate |
| sum | O(n) bounded-cost arithmetic | O(1) accumulator | Big integers change costs |
| any / all | O(n) worst, O(1) best | O(1) | Short-circuit |
| len for built-in containers | O(1) | O(1) | Custom __len__ can differ |
| abs / sign comparison | O(1) fixed word | O(1) | Big integer costs vary |
| reversed(sequence) | O(1) construction, O(n) consumption | O(1) iterator | Materializing requires O(n) |
| enumerate(iterable) | O(1) construction, O(n) consumption | O(1) iterator | Excludes underlying iterable cost |
| zip of p iterables | O(p) construction, O(np) consumption | O(p) iterator | Stops at shortest unless strict behavior matters |
| map / filter | O(1) construction for fixed arity, O(n) consumption plus callbacks | O(1) iterator | Not a materialized result |
| list comprehension | O(n) plus body cost | O(n) result | Use output length for filtered result |
| set / dict comprehension | Expected O(n) plus body cost | O(u) retained | Collisions may worsen |
| Generator expression / function call | O(1) typical creation | O(1) initial state | First iterable evaluation and suspended locals separate |
| range construction | O(1) fixed-word work | O(1) objects | Length of huge ranges may overflow len |
| range membership for int | O(1) fixed-word arithmetic | O(1) | Other types may require iteration |
| list(range(n)) | O(n) | O(n) result | Materializes values |
| sorted(iterable) | O(n log n) worst, O(n) best | O(n) result and O(n) temporary worst | Stable, adaptive sort |
| list.sort | O(n log n) worst, O(n) best | O(n) temporary worst | In-place API is not constant auxiliary space |
| copy.copy built-in mutable container | O(n) typical | O(n) result | References reused |
| copy.deepcopy | O(nodes+references) for ordinary object graphs | O(nodes+references) result and memo | Custom copy methods, hashing and depth may change cost |

## Standard-library algorithms and iterators

| Operation / algorithm | Time | Space | Conditions and notes |
|---|---|---|---|
| heapq.heapify | O(n) | O(1) auxiliary | In-place bottom-up construction |
| heapq.heappush / heappop | O(log n) heap work, amortized allocation | O(1) heap work | List resize can add O(n) worst per operation |
| heapq.heappushpop / heapreplace | O(log n) | O(1) | Combined operation |
| Heap peek | O(1) | O(1) | heap[0] |
| Heap arbitrary search | O(n) | O(1) | Not a sorted array |
| heapq.nlargest / nsmallest | O(n log(k+1)) worst for 1≤k≤n | O(k) plus result | May sort when k≥n, k=1 linear |
| heapq.merge of k sorted streams | O(k+N log(k+1)) | O(k) | N total produced items, lazy output |
| bisect_left / bisect_right | O(log n) comparisons | O(1) | Random access sorted sequence |
| bisect.insort | O(n) overall | O(n) transient worst on resize | Search plus shifting |
| itertools.chain of p inputs | O(N+p) consumption | O(1) active iterator plus input references | N total elements |
| itertools.accumulate | O(n) consumption plus operation cost | O(1) state | Lazy prefix values |
| itertools.islice | O(number of consumed input items) | O(1) | Skipping still consumes items |
| itertools.product | O(p·P) full output | O(sum of pool lengths+p) retained | P product of pool sizes, input pools materialized |
| itertools.permutations(a,r) | O(r·P+n) full output upper bound | O(n+r) retained | P=n!/(n-r)!, distinct positions |
| itertools.combinations(a,r) | O(r·C+n) full output upper bound | O(n+r) retained | C=binomial(n,r), for r≥1 |
| itertools.combinations_with_replacement | O(n+r·C) full output upper bound | O(n+r) retained | C=binomial(n+r-1,r) for n≥1,r≥1 |
| functools.cache / lru_cache hit | Expected O(1) with fixed-cost key | O(1) per access typical | Arguments hashed, cache stores arguments/results |
| Memoized recursion using cache | O(S·T) plus key/body costs | O(S+depth) for fixed-size keys/results | S states, T work per state |
| re matching | Pattern and engine dependent | Pattern and engine dependent | Backtracking regex can be exponential; do not promise linear time |

## Sorting, searching and array patterns

| Operation / algorithm | Time | Space | Conditions and notes |
|---|---|---|---|
| Linear search | O(n) | O(1) | Best O(1) |
| Binary search | O(log n) | O(1) iterative | Sorted or monotone predicate |
| First / last occurrence | O(log n) | O(1) | Boundary search |
| Rotated sorted array search | O(log n) distinct, O(n) worst with duplicates | O(1) | Ambiguous halves may require shrinking |
| Binary search on answer | O(Tcheck·log(R+1)) | O(space of check) | R candidate range size |
| Median of two sorted arrays | O(log(min(n,m)+1)) | O(1) | Partition search |
| Bubble sort | O(n²) worst, O(n) best with early exit | O(1) | Stable with strict swaps |
| Selection sort | O(n²) | O(1) | Standard variant unstable |
| Insertion sort | O(n²) worst, O(n) best | O(1) | Stable standard implementation |
| Merge sort | O(n log n) | O(n) | Standard array merge with indices/buffer |
| Randomized quicksort | Expected O(n log n), worst O(n²) | Expected O(log n) stack, worst O(n) | In-place partition, no slice copies |
| Heap sort | O(n log n) | O(1) | Iterative in-place heap; heapq into new list differs |
| Counting sort | O(n+R) | O(n+R) | Stable output version, R key range |
| Radix sort | O(d(n+R)) | O(n+R) | d digits, R radix, stable digit sort |
| Bucket sort | Expected O(n+k) under suitable distribution, worst O(n²+k) | O(n+k) | k buckets; assumes insertion sorting within buckets |
| Randomized quickselect | Expected O(n), worst O(n²) | O(1) iterative in place | Find rank, not sorted output |
| Merge two sorted arrays | O(n+m) | O(n+m) result | If first has capacity, backward merge O(1) auxiliary |
| Modified merge sort inversion count | O(n log n) | O(n) | Count cross pairs before merging |
| Hash membership / frequency scan | Expected O(n) | O(u) | u distinct elements |
| Two Sum hash map | Expected O(n) | O(n) | Check complement before insertion |
| Sort + two pointers pair sum | O(n log n) including sort | O(n) CPython sort worst | Scan alone O(n), O(1) auxiliary |
| 3Sum | O(n²) including sort | O(n) sort auxiliary, output separate | Deduplicate |
| Read/write compaction | O(n) | O(1) | Mutable array |
| Dutch national flag | O(n) | O(1) | Three classes, unstable |
| Cyclic placement / index marking | O(n) | O(1) | Relevant values in index domain |
| Boyer–Moore majority | O(n) | O(1) | Verify existence if not guaranteed |
| Kadane maximum sum | O(n) | O(1) | Nonempty segment convention |
| Maximum product subarray | O(n) | O(1) fixed-word arithmetic | Track both extrema |
| Prefix/suffix product except self | O(n) | O(1) excluding O(n) result | No division required |
| Next permutation | O(n) | O(1) | Reverse suffix in place |
| Matrix traversal / rotation | O(rc) | O(1) for traversal or in-place square rotation | New rectangular rotation needs output |
| Fixed-size window | O(n) | O(1) for scalar aggregate | O(k) for some maintained structures |
| Variable sliding window | O(n) with amortized constant updates | O(u) for frequency map | Monotone validity required |
| Exactly-K via two atMost counts | O(n) expected when each count linear | O(u) | Integer property, valid atMost method |
| Prefix sum 1D | O(n) build, O(1) query | O(n) stored | Static array |
| Prefix sum 2D | O(rc) build, O(1) rectangle query | O(rc) stored | Inclusion-exclusion |
| Difference array | O(n+q) offline total | O(n) | q range additions |
| Exact subarray sum via prefix map | Expected O(n) | O(n) | Frequency or earliest-index depending on objective |
| Prefix XOR count | Expected O(n) | O(n) | XOR cancellation, count definition matters |
| Shortest signed-sum subarray | O(n) | O(n) | Prefix + monotone deque |

## Linked lists, stacks, queues, heaps, trees and tries

| Operation / algorithm | Time | Space | Conditions and notes |
|---|---|---|---|
| Linked list access/search | O(n) | O(1) | Sequential traversal |
| Linked list insert/delete given predecessor | O(1) | O(1) | Finding predecessor separately may be O(n) |
| Reverse singly linked list | O(n) | O(1) | Iterative pointers |
| Merge sorted linked lists | O(n+m) | O(1) | Reuse existing nodes |
| Floyd cycle detection | O(n) | O(1) | n reachable nodes |
| Linked list middle / nth from end | O(n) | O(1) | Two pointers |
| Copy random-pointer list | Expected O(n) | O(n) map, output separate | Interleaving alternative O(1) auxiliary with mutation |
| Stack push/pop with list | O(1) amortized | O(n) stored stack | Resize may cost O(n) |
| Balanced brackets | O(n) | O(n) | Stack |
| Monotonic stack | O(n) | O(n) | Each index pushed/popped once |
| Largest histogram rectangle | O(n) | O(n) | Monotonic stack |
| Queue via deque | O(1) enqueue/dequeue | O(n) stored | No front list shifting |
| Monotonic deque window extrema | O(n) | O(k) | Window size k, output separate |
| Binary heap build | O(n) | O(n) stored, O(1) build auxiliary | Heapify existing array |
| Bounded top-k heap | O(n log(k+1)) | O(k) | k positive |
| Two-heap streaming median | O(log n) amortized insertion, O(1) query | O(n) stored | Maintain balanced sizes |
| Merge k sorted lists | O(k+N log(k+1)) | O(k) auxiliary | N total elements |
| Binary tree DFS traversal | O(n) | O(h) stack | h tree height, output separate |
| Binary tree BFS traversal | O(n) | O(w) | w maximum level width |
| BST search / insert / delete | O(h) | O(1) iterative search, O(h) recursive | Unbalanced worst h=n |
| Balanced BST operations | O(log n) | O(n) stored | Not provided by ordinary Python list |
| Validate BST | O(n) | O(h) | Propagate bounds |
| BST kth smallest | O(h+k) | O(h) | Early-stop inorder |
| Tree diameter / max path | O(n) | O(h) | Bottom-up DFS |
| LCA single query general binary tree | O(n) | O(h) | Both nodes assumed present or verify |
| LCA single query BST | O(h) | O(1) iterative | Ordering and presence assumptions |
| Tree construction from traversals | Expected O(n) | O(n) map+stack, output separate | Unique keys, no slicing |
| Serialize/deserialize tree | O(n) tokens | O(n) typical | Character/number encoding cost separate |
| Tree path enumeration | O(n+S) | O(h) working path, S output | S total returned path lengths |
| Trie insertion / exact or prefix search | O(L) expected with dict children | O(L) new nodes insertion, O(1) lookup auxiliary | L key length |
| Trie wildcard search | O(visited nodes) | O(L) recursion | Worst exponential branching |
| Autocomplete via trie | O(L+visited subtree+S) | O(depth) DFS plus output S | Traversal and ranking costs separate |
| Binary trie max XOR | O(nB) | O(nB) | B bit width |
| Trie + board word search | O(dictionary characters+rc·4^L) conservative upper | O(trie size+L) with in-place marks | No cell reuse, output separate |

## Recursion, backtracking, greedy and graph algorithms

| Operation / algorithm | Time | Space | Conditions and notes |
|---|---|---|---|
| Factorial recursion | O(n) arithmetic operations | O(n) stack | Actual integer multiplication grows |
| Naive Fibonacci | O(phi^n) calls | O(n) stack | Arithmetic cost excluded |
| Memoized Fibonacci | O(n) arithmetic operations | O(n) | Rolling version O(1) integer objects |
| Subsets | O(n·2^n) materialized | O(n) auxiliary | Output size exponential |
| Permutations | O(n·n!) materialized | O(n) auxiliary | Output separate |
| Combinations choose k | O(k·C(n,k)) output work plus search | O(k) stack typical | Prune impossible suffixes, k≥1 |
| N-Queens backtracking | O(n!) candidate placements upper with constant-time checks | O(n) auxiliary | Board output can add O(n²) per solution |
| Combination sum | Exponential/output-dependent | O(depth) plus sorting if used | Positive values bound reuse depth |
| Meet in the middle subset sum | O(n·2^(ceil(n/2))) typical sorting approach | O(2^(ceil(n/2))) | Enumerated half sums |
| Merge intervals | O(n log n) | O(n) Python sort worst, result separate | Sorted scan linear |
| Insert interval into sorted disjoint list | O(n) | O(1) auxiliary excluding output | Endpoint semantics matter |
| Unweighted interval scheduling / stabbing | O(n log n) | O(n) CPython sort worst | Distinct greedy proofs |
| Sweep line maximum overlap | O(n log n) | O(n) | Sort endpoint events |
| Jump game greedy | O(n) | O(1) | Standard nonnegative jump lengths |
| Gas station | O(n) | O(1) | Standard additive circular resource problem |
| Weighted job scheduling | O(n log n) | O(n) | Sort + binary search + DP |
| BFS / DFS adjacency list | O(V+E) | O(V) | Input adjacency excluded |
| Adjacency matrix traversal | O(V²) | O(V) visited/frontier | Matrix itself O(V²) |
| Grid flood fill | O(rc) | O(rc) worst frontier/visited | In-place marking can remove separate visited array |
| Multi-source BFS | O(V+E) | O(V) | All sources initialized together |
| Bidirectional BFS | O(V+E) worst | O(V) | Reverse adjacency assumed available |
| 0-1 BFS | O(V+E) | O(V+E) conservative lazy deque bound | Weights exactly 0 or 1 |
| Lazy-heap Dijkstra | O(V+E log(E+1)) | O(V+E) | Nonnegative weights, stale entries skipped |
| Bellman–Ford | O(VE+V) | O(V) | In-place standard passes, negative cycle check |
| Bounded-edge relaxation K rounds | O(K(V+E)+V) | O(V) | Copy previous distance layer each round |
| Floyd–Warshall | O(V³) | O(V²) distance table | In-place on supplied matrix uses O(1) extra |
| Topological sort | O(V+E) | O(V) | Kahn or DFS; detect cycles |
| DAG shortest / longest path | O(V+E) | O(V) | Acyclic dependency order |
| DSU initialization | O(V) | O(V) stored | Parent and rank/size |
| DSU find / union | O(alpha(V)) amortized | O(1) iterative auxiliary | Path compression + union by size/rank |
| Kruskal MST | O(V+E log(E+1)) | O(V+E) if sorting/copying edges | DSU alone O(V) |
| Indexed-heap Prim | O((V+E) log(V+1)) | O(V) | Adjacency input excluded, true decrease-key |
| Lazy-heap Prim | O(V+E log(E+1)) | O(V+E) | Python heap may hold stale edges |
| Dense Prim | O(V²) | O(V) | Implicit pair weights computed on demand |
| Bridges / articulation points | O(V+E) | O(V) | Low-link DFS; parallel edge IDs |
| Strongly connected components | O(V+E) | O(V) Tarjan | Kosaraju needs reverse graph if not supplied |
| Eulerian trail Hierholzer | O(V+E) | O(V+E) | Stack/output and edge bookkeeping, sorting extra |
| Hopcroft–Karp matching | O((V+E) sqrt(V)) | O(V+E) including adjacency | Bipartite graph, V total vertices |
| Edmonds–Karp max flow | O(VE²) | O(V+E) residual adjacency | Capacity arithmetic assumed bounded |
| State-space BFS | O(S+T) | O(S) | S reachable states, T transitions, adjacency generated on demand |
| State-space Dijkstra | O(S+T log(T+1)) | O(S+T) | Lazy heap, nonnegative costs |

## Dynamic programming

| Operation / algorithm | Time | Space | Conditions and notes |
|---|---|---|---|
| General memo/tabulation | O(S·T) | O(S+depth) memo or O(S) table | T work per state, fixed-size state keys/results |
| House robber / take-skip DP | O(n) | O(1) | Rolling states |
| Climbing stairs | O(n) | O(1) integer objects | Large integer values change arithmetic |
| 0/1 knapsack | O(nW) | O(W) | One integer capacity; pseudo-polynomial |
| Two-capacity knapsack | O(nW1W2) | O(W1W2) | Preprocessing cost separate |
| Unbounded knapsack / coin change | O(nW) | O(W) | Positive weights, loop order matters |
| Subset sum decision | O(nW) | O(W) | Nonnegative integers and bounded target |
| Grid path DP | O(rc) | O(c) | Row-compress where dependencies allow |
| Longest common subsequence length | O(nm) | O(min(n,m)) | Full reconstruction commonly O(nm) table |
| Edit distance | O(nm) | O(min(n,m)) | Distance only, reconstruction extra |
| LIS quadratic | O(n²) | O(n) | DP lengths, predecessor optional |
| LIS binary search | O(n log n) | O(n) | Tails for length; reconstruction extra bookkeeping |
| Count LIS quadratic | O(n²) | O(n) | Track counts and lengths |
| Palindrome substring center expansion | O(n²) | O(1) | Indices only, returned slice extra |
| Longest palindromic subsequence | O(n²) | O(n) length-only rolling DP | Full table O(n²) |
| Interval DP with all split points | O(n³) | O(n²) | O(n²) states, O(n) transitions |
| Word break using trie | O(D+nL) | O(D+n) | D dictionary characters, L max word length |
| Word break naive slicing | O(n³) conservative | O(n+D) retained plus slice transient | O(n²) candidates may copy/hash length O(n) |
| Stock DP fixed states | O(n) | O(1) | Constant transactions/cooldown states |
| Stock DP at most k trades | O(nk) | O(k) | Rolling states |
| Bitmask TSP-style DP | O(n²·2^n) | O(n·2^n) | State mask and last |
| Digit DP | O(d·S·b) | O(dS) | d digits, S constraint states per position including flags, base b |
| Tree DP constant states | O(n) | O(h) recursive when child results combined incrementally | May store O(n) results for reconstruction |
| Profile DP | O(rows·S·T) | O(S) rolling when possible | S frontier states, T transition work |
| Weighted interval DP | O(n log n) | O(n) | Binary search compatible jobs |

## String matching, advanced structures and mathematics

| Operation / algorithm | Time | Space | Conditions and notes |
|---|---|---|---|
| KMP prefix table | O(m) | O(m) | Pattern length m |
| KMP all matches | O(n+m) | O(m) auxiliary | Output positions separate |
| Z algorithm | O(n) | O(n) | Z array |
| Rolling hash preprocessing | O(n) | O(n) | Fixed modulus arithmetic |
| Rolling hash substring query | O(1) | O(1) | Hash comparison not exact proof |
| Manacher palindrome radii | O(n) | O(n) | Longest palindrome in linear time |
| Fenwick build | O(n) | O(n) stored | Linear construction for sums |
| Fenwick point add / prefix sum | O(log n) | O(1) iterative auxiliary | Range sum via inverse |
| Segment tree build | O(n) | O(n) stored | Associative merge |
| Segment tree point update / range query | O(log n) | O(log n) recursive stack or O(1) iterative | Constant-time merge |
| Lazy segment tree range update/query | O(log n) typical | O(n) stored, O(log n) stack | Compatible composable updates |
| Coordinate compression | O(n log n) | O(n) | Known keys, preserve distance separately |
| Sparse table build | O(n log n) | O(n log n) | Idempotent RMQ use case |
| Sparse table range min/max/GCD | O(1) | O(1) | Overlapping blocks require idempotence |
| Binary lifting build | O(n log n) | O(n log n) | Static rooted tree |
| Binary lifting ancestor / LCA query | O(log n) | O(1) iterative | Table covers query depth |
| Mo offline queries | O(q log q+(n+q)sqrt(n)·Tmove) typical | O(n+q) typical | Block size sqrt(n), add/remove cost Tmove |
| LRU cache | Expected O(1) get/put | O(k) stored | Hash map + doubly linked list |
| LFU cache | Expected O(1) get/put | O(k) stored | Frequency buckets with recency ties |
| RandomizedSet | Expected amortized O(1) insert/remove/random | O(n) | Array + map, uniform random index |
| Min stack | O(1) operation amortized with list | O(n) | Auxiliary minima |
| Time map historical lookup | O(log(t+1)) query, O(1) amortized append | O(N) total records | Ordered writes, t records for key |
| Euclidean GCD | O(log min(a,b)) remainder steps for positive inputs | O(1) integer objects | Big-int division cost separate |
| LCM via GCD | O(log min(a,b)) arithmetic steps | O(1) integer objects | Handle zeros |
| Trial division factorization | O(sqrt(n)) trial steps worst | O(1) excluding factors | Positive n |
| Sieve of Eratosthenes | O(n log log n) | O(n) | Boolean or byte storage |
| Binary exponentiation | O(log(e+1)) multiplications | O(1) integer objects | Nonnegative exponent e, bit costs separate |
| Modular exponentiation | O(log(e+1)) modular multiplications | O(1) integer objects | Modulus size affects arithmetic |
| Fermat modular inverse | O(log p) modular multiplications | O(1) integer objects | Prime p, nonzero residue |
| Factorial and inverse factorial tables | O(n+log p) modular operations | O(n) | Prime p and n<p, one inverse then backward fill |
| nCr query after factorial tables | O(1) modular operations | O(1) | Same preconditions |
| Pascal triangle DP | O(n²) arithmetic operations | O(n) rolling row or O(n²) full table | Big integers may grow |
| XOR cancellation | O(n) fixed-width operations | O(1) | Pairs cancel |
| Bit scan / popcount | O(B) bit-loop iterations | O(1) integer objects | Python bigint operation cost additional |
| Count bits for 0..n | O(n) | O(n) result | DP recurrence with bounded-cost operations |
| Enumerate all mask-submask pairs | O(3^n) iterations | O(1) working masks | Output excluded |
| Power-of-two test | O(1) fixed word | O(1) | Require positive input |

## Python-specific cost considerations

- Python integers are arbitrary precision. For B-bit operands, ordinary addition/comparison/bitwise operations can require O(B) bit work in the worst case; multiplication and division use size- and implementation-dependent algorithms. Count arithmetic operations separately from bit complexity, especially for factorials, exact counts and exponentiation.
- Python 3.10–3.13 public heapq operations use min-heaps. Negate numeric priorities for portable max-priority behavior; Python 3.14+ adds public max-heap functions. Heap entries with equal priority may require a tie-breaker to avoid comparing incomparable payloads.
- Hash lookup bounds depend on the key's hash/equality cost and table behavior. A new long string or tuple key can cost linear time to hash. Do not assume every hash operation has a constant worst-case bound.
- Slicing copies references or characters in typical partial-slice cases. A recursion using copies can cost more than its index-based equivalent. In-place sorting does not imply O(1) auxiliary space.
- Iterator creation and consumption are distinct. Materializing lazy results adds time and storage; generator frames may retain large objects.
- Recursive Python code uses stack frames; deep recursion can fail even when the asymptotic time is acceptable. Prefer iterative traversal where depth can be large.
- CPython allocation, reference counting, destructor execution, garbage collection, and user-defined methods are excluded from simple primitive-operation models except where noted.

## Constraint interpretation

| Input scale | Typical candidates (not guarantees) |
|---|---|
| n up to 10 | Backtracking/permutations; 10! already exceeds 3.6 million |
| n up to 20 | Subsets or bitmask DP; account for states and transitions |
| n around 30–40 | Meet in the middle; half-size storage can still be large |
| n around 100 | Cubic algorithms may fit, depending on constants |
| n around 1,000 | Quadratic work may fit |
| n around 5,000 | Prefer O(n log n) or O(n); quadratic is 25 million iterations |
| n around 100,000 | Usually O(n log n) or O(n) |
| n around 1,000,000 | Prefer linear or efficient subquadratic algorithms; memory matters |
| Value near 10^9 or 10^18 | Consider logarithmic arithmetic or search, not iteration over the entire value range |

These are estimates, not universal limits. Include test-case totals, numeric bit width, query count, recursion, input/output size, time limit and memory limit.

## References

- [CPython built-in operation complexity](https://docs.python.org/3/builtins/time-complexity.html) (implementation reference; availability depends on documentation version)
- [Python heapq documentation](https://docs.python.org/3/library/heapq.html)
- [Python bisect documentation](https://docs.python.org/3/library/bisect.html)
- [Python collections documentation](https://docs.python.org/3/library/collections.html)
- [Python itertools documentation](https://docs.python.org/3/library/itertools.html)
- [Python sorting techniques](https://docs.python.org/3/howto/sorting.html)
- [Python copy documentation](https://docs.python.org/3/library/copy.html)
- [DSA pattern cheat sheet](pattern_cheatsheet_guide.md)

The algorithm tables give standard theoretical bounds under their stated assumptions; they are not benchmark measurements or claims that every implementation in the repository has been audited.
