# Gap Drills
# Classify every Weak/Blank here. Muscle = cold-write drill. Conceptual = fresh problem drill.
# Purge Closed rows older than 7 days.
#
# Format: | Pattern | Type | Drill / Notes | Status | Added |

| Pattern | Type | Drill / Notes | Status | Added |
|---|---|---|---|---|
| two-pointer | Conceptual | Solve Two Sum II - Input Array Is Sorted (https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/) — opposite-ends two-pointer driven by a target sum, not area | Open | 2026-07-25 |
| monotonic-stack | Conceptual | Solve Next Greater Element II (https://leetcode.com/problems/next-greater-element-ii/) — CIRCULAR array (iterate 2n, push only in first pass) and map result by VALUE, vs today's linear scan storing a DISTANCE | Open | 2026-08-11 |
| binary-search | Conceptual | Solve Capacity To Ship Packages Within D Days (https://leetcode.com/problems/capacity-to-ship-packages-within-d-days/) — same search-on-answer reduction, but the predicate GREEDILY PACKS a running sum (contiguity constraint), and low = max(weights) not 1 | Open | 2026-08-14 |
| heap | Conceptual | Solve Kth Largest Element in an Array (https://leetcode.com/problems/kth-largest-element-in-an-array/) — same size-K heap, but keep K LARGEST (min-heap, evict smallest) and return the heap top, vs today's max-heap keeping K smallest pairs | Open | 2026-08-20 |
| tree-dfs | Conceptual | Solve Maximum Depth of Binary Tree (https://leetcode.com/problems/maximum-depth-of-binary-tree/) — plain tree DFS returning a value up (no bounds passed down), vs today's top-down constraint propagation | Open | 2026-10-12 |
| graph-dfs | Conceptual | Solve Clone Graph (https://leetcode.com/problems/clone-graph/) — graph DFS/BFS with a visited map (old node → copy) instead of a visited flag, no cycle/component logic; vs today's parent-tracked cycle detection | Open | 2026-10-15 |
| bfs | Conceptual | Solve Level Order Sum (https://www.hellointerview.com/learn/code/breadth-first-search/level-order-sum) — plain level-order BFS with a per-level aggregate and no position bookkeeping, vs today's position-indexed width | Open | 2026-10-16 |
| graph-bfs | Conceptual | Solve Course Schedule II (https://leetcode.com/problems/course-schedule-ii/) — same Kahn indegree BFS, but RETURN the topological order (empty array on cycle) instead of a bool; edge direction now matters | Open | 2026-10-18 |
| linked-list | Conceptual | Solve Remove Nth Node From End of List (https://leetcode.com/problems/remove-nth-node-from-end-of-list/) — fast/slow with a fixed gap and pointer rewiring (dummy head), no reversal or middle-finding; vs today's reverse-half compare | Open | 2026-10-19 |
| dp-1d | Conceptual | Solve Counting Bits (https://leetcode.com/problems/counting-bits/) — 1D dp where the recurrence comes from bit structure (i>>1 + low bit) instead of a last-piece split over a string | Open | 2026-10-22 |
| binary-search | Conceptual | Solve Find Minimum in Rotated Sorted Array (https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/) — same rotated array, but no target: compare mid with hi to locate the pivot (lo<hi loop, hi=mid), vs today's sorted-half range check | Open | 2026-10-23 |
| greedy | Conceptual | Solve Gas Station (https://leetcode.com/problems/gas-station/) — greedy on a circular route: reset the start when the running tank goes negative, vs today's single running-min scan | Closed | 2026-11-04 |
| greedy | Conceptual | Solve Jump Game (https://leetcode.com/problems/jump-game/) — greedy on reachability: track one furthest-reachable bound, with no running balance or start reset like Gas Station | Open | 2026-11-28 |
| monotonic-stack | Conceptual | Solve Car Fleet (https://leetcode.com/problems/car-fleet/) — monotonic stack over sorted arrival times, where a car merges into the fleet ahead instead of finding a nearest-shorter boundary like today's histogram | Open | 2026-11-19 |
