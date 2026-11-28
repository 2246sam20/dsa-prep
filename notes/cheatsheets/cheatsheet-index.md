# Cheatsheet Index — Coach lookup only
# keyword → file § section · card (optional)
# A `· card.md` ref means a solved card exists for that variant (post-solve Step 4 syncs it).
# No ref = template only, not yet backed by a solve.

## G1 · Foundation  (group1-foundation.md)
array, prefix sum, sort, fill               → § ARRAY
hashmap, frequency, computeifabsent         → § HASHMAP
complement lookup, two sum, target pair     → § HASHMAP
prefix sum + hashmap, subarray sum          → § HASHMAP
hashset, intersection, two arrays           → § HASHSET
hashset, cycle detection, seen tracking     → § HASHSET
hashset, sequence start, consecutive        → § HASHSET
linked list, reverse half, palindrome       → § TWO POINTER        · palindrome-linked-list-solved.md
two pointer, opposite ends, slow fast       → § TWO POINTER
two pointer, fix largest, count pairs, triangle → § TWO POINTER    · valid-triangle-number-solved.md
sliding window, variable, fixed, anagram    → § SLIDING WINDOW
sliding window, two ends, prefix+suffix, k   → § SLIDING WINDOW       · maximum-points-cards-solved.md
sliding window, fixed k, distinct, freq map  → § SLIDING WINDOW       · maximum-sum-distinct-subarrays-length-k-solved.md
intervals, merge, overlap, meeting rooms    → § INTERVALS
min heap, end times, count rooms, peak overlap → § INTERVALS (min-heap of end times) · meeting-rooms-ii-solved.md
intervals, min removals, non-overlapping, sort by end, greedy keep earliest end → § INTERVALS (greedy sort-by-end variant) · non-overlapping-intervals-solved.md
greedy, circular route, gas station, reset start, running balance → § GREEDY (reset start on negative run) · gas-station-solved.md
treemap, ceiling, floor, firstkey           → § TREEMAP
string, stringbuilder, char, utilities      → § UTILITIES

## G2 · Linear  (group2-linear.md)
stack, deque, push pop peek                 → § STACK
monotonic stack, next greater, next smaller → § MONOTONIC STACK
bfs, queue, level order, unweighted path    → § QUEUE / BFS
multi source bfs, rotting, walls gates      → § MULTI-SOURCE BFS
bfs carry forward, inverse weight           → § QUEUE / BFS
heap, priority queue, k largest, k smallest → § HEAP
two heap, find median                       → § HEAP
merge k sorted, k-way merge, heap of heads, linked lists → § HEAP (merge K sorted lists variant) · merge-k-sorted-lists-solved.md

## G3 · Trees  (group3-trees.md)
tree dfs, preorder, inorder, postorder      → § TREE DFS
diameter, max path sum, global variable     → § POST-ORDER GLOBAL
balanced, sentinel, -1 pattern              → § DFS WITH SENTINEL
bst, validate bst, long bounds              → § BST PATTERNS       · validate-bst-solved.md
kth smallest, iterative inorder             → § BST PATTERNS
level order tree, bfs tree                  → § TREE BFS
vertical order, column tracking             → § TREE BFS
max width, position index, 2p+1 2p+2        → § TREE BFS           · maximum-width-of-binary-tree-solved.md
construct tree, build from traversals       → § CONSTRUCT TREE
lca, lowest common ancestor                 → § LCA

## G4 · Graphs  (group4-graphs.md)
adjacency list, build graph                 → § BUILD ADJACENCY LIST
dfs graph, flood fill, components           → § DFS ON GRAPH
cycle detection, undirected, directed       → § CYCLE DETECTION
topological sort, kahn, indegree            → § TOPOLOGICAL SORT   · course-schedule-solved.md
bipartite, 2-coloring                       → § BIPARTITE CHECK
dijkstra, weighted shortest path            → § DIJKSTRA          · network-delay-time-solved.md
k stops, hop limit, cheapest flights, bfs levels → § DIJKSTRA (Hop-Limited variant) · cheapest-flights-within-k-stops-solved.md
bottleneck path, minimax, max edge, min effort, grid heights → § DIJKSTRA (Bottleneck variant) · path-with-minimum-effort-solved.md
union find, path compression                → § UNION-FIND
mst, kruskal                               → § MST KRUSKAL
mst, prim, connect all points              → § MST PRIM
mst, prim, virtual node, well pipe        → § MST PRIM

## G5 · Binary Search  (group5-binary-search.md)
binary search, standard                     → § STANDARD
first occurrence, leftmost                  → § FIRST OCC
last occurrence, rightmost                  → § LAST OCC
insertion point, lower bound                → § LOWER BOUND
search on answer, minimum speed, capacity   → § SEARCH ANSWER          · apple-harvest-solved.md
search on answer, split array, minimize max, contiguous blocks, greedy pack → § SEARCH ANSWER (greedy-pack variant) · split-array-largest-sum-solved.md
rotated array, find minimum rotated         → § ROTATED ARRAY        · search-in-rotated-sorted-array-solved.md
peak element                               → § FIND PEAK
2d matrix binary search                    → § 2D MATRIX

## G6 · Backtracking  (group6-backtracking.md — seeded 2026-10-17 with tree path-tracking; skeleton take/skip added 2026-10-18; grid search added 2026-10-21; constraint-pruned build added 2026-10-29; combination/n-queens section added as solved)
backtracking, tree paths, root-to-leaf, path sum → § TREE PATH-TRACKING  · path-sum-ii-solved.md
backtracking, subsets, permutations         → § SKELETON           · subsets-solved.md
combination sum, n-queens                  → § COMBINATION / CONSTRAINT
word search grid, mark unmark visited       → § GRID SEARCH         · word-search-solved.md
generate parentheses, balanced brackets, count gate, fixed-length build → § CONSTRAINT-PRUNED BUILD · generate-parentheses-solved.md

## G7 · DP  (group7-dp.md — seeded 2026-10-22 after 2nd DP problem; 1D last-piece + 2D grid-paths)
dp, 1d, house robber, coin change          → § 1D DP
dp, 1d, count ways, last piece, decode     → § 1D DP               · decode-ways-solved.md
dp, 1d, word break, dictionary, partition exists, suffix → § 1D DP (suffix partition) · word-break-solved.md
dp, 2d, grid, lcs, edit distance           → § 2D DP
dp, 2d, grid paths, count paths, rolling row → § 2D DP             · unique-paths-solved.md
dp, 2d, subsequence, take skip, lis, prev index → § 2D DP (take/skip) · longest-increasing-subsequence-solved.md
dp, 2d, subset sum, knapsack, 0/1, target, capacity, take skip remaining → § 2D DP (0/1 take/skip + remaining-target) · subset-sum-equals-target-solved.md
dp, 2d, two strings, lcs, common subsequence, edit distance, prefix match, drop one side → § 2D DP (two-string prefix match) · longest-common-subsequence-solved.md
dp, memoization, top-down                  → § 1D DP               · decode-ways-solved.md

## G8 · Advanced  (group8-advanced.md)
trie, insert search startswith              → § TRIE
trie wildcard, dot match                    → § TRIE WILDCARD
heap design, sift up, sift down             → § HEAP DESIGN
