# Gap Drills
# Classify every Weak/Blank here. Muscle = cold-write drill. Conceptual = fresh problem drill.
# Purge Closed rows older than 7 days.
#
# Format: | Pattern | Type | Drill / Notes | Status | Added |

| Pattern | Type | Drill / Notes | Status | Added |
|---|---|---|---|---|
| two-pointer | Conceptual | Solve Two Sum II - Input Array Is Sorted (https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/) — opposite-ends two-pointer driven by a target sum, not area | Open | 2026-07-25 |
| sliding-window | Conceptual | Solve Longest Substring Without Repeating Characters (https://leetcode.com/problems/longest-substring-without-repeating-characters/) — VARIABLE-size window (expand/shrink on a validity condition), vs today's fixed-size two-ends window | Open | 2026-08-02 |
| intervals | Conceptual | Solve Insert Interval (https://leetcode.com/problems/insert-interval/) — merging a NEW interval into an already-sorted non-overlapping list, vs today's simple overlap detection | Closed | 2026-08-04 |
| intervals | Conceptual | Solve Non-Overlapping Intervals (https://leetcode.com/problems/non-overlapping-intervals/) — greedy MIN REMOVALS to eliminate overlaps (sort by end time), vs today's merge-in-place | Open | 2026-08-04 |
| monotonic-stack | Conceptual | Solve Next Greater Element II (https://leetcode.com/problems/next-greater-element-ii/) — CIRCULAR array (iterate 2n, push only in first pass) and map result by VALUE, vs today's linear scan storing a DISTANCE | Open | 2026-08-11 |
| binary-search | Conceptual | Solve Capacity To Ship Packages Within D Days (https://leetcode.com/problems/capacity-to-ship-packages-within-d-days/) — same search-on-answer reduction, but the predicate GREEDILY PACKS a running sum (contiguity constraint), and low = max(weights) not 1 | Open | 2026-08-14 |
| heap | Conceptual | Solve Kth Largest Element in an Array (https://leetcode.com/problems/kth-largest-element-in-an-array/) — same size-K heap, but keep K LARGEST (min-heap, evict smallest) and return the heap top, vs today's max-heap keeping K smallest pairs | Open | 2026-08-20 |
