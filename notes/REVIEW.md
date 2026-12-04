# SRS Review Index
# Source of truth for review scheduling. Update this file whenever:
# - A new card is added (append row)
# - A review is completed (update Stage, Review Date, Last Rating, Review Count)
# - A card graduates (mark Graduated=Yes)
#
# Format: | File | Problem | Tag | Stage | Review Date | Last Rating | Review Count | Graduated |
# Intervals: Stage 1=1d  Stage 2=3d  Stage 3=10d  Stage 4=21d  Stage 5=45d  Stage 6=90d

| File | Problem | Tag | Stage | Review Date | Last Rating | Review Count | Graduated |
|---|---|---|---|---|---|---|---|
| container-with-most-water-solved.md | Container With Most Water | two-pointer | 5 | 2026-12-12 | Strong | 5 | No |
| 3sum-solved.md | 3-Sum | two-pointer | 6 | 2027-02-22 | Strong | 3 | Yes |
| maximum-points-cards-solved.md | Maximum Points You Can Obtain from Cards | sliding-window | 5 | 2026-12-26 | Strong | 3 | No |
| maximum-sum-distinct-subarrays-length-k-solved.md | Maximum Sum of Distinct Subarrays With Length K | sliding-window | 4 | 2026-11-24 | Okay | 3 | No |
| can-attend-meetings-solved.md | Can Attend Meetings | intervals | 5 | 2026-12-04 | Strong | 2 | No |
| insert-interval-solved.md | Insert Interval | intervals | 5 | 2026-12-05 | Strong | 3 | No |
| daily-temperatures-solved.md | Daily Temperatures | monotonic-stack | 5 | 2026-12-04 | Strong | 2 | No |
| linked-list-cycle-solved.md | Linked List Cycle | two-pointer / fast-slow | 5 | 2026-12-11 | Strong | 3 | No |
| apple-harvest-solved.md | Apple Harvest (Koko Eating Bananas) | binary-search / search-on-answer | 5 | 2026-12-04 | Strong | 2 | No |
| k-closest-points-to-origin-solved.md | K Closest Points to Origin | heap | 5 | 2026-12-05 | Strong | 2 | No |
| validate-bst-solved.md | Validate Binary Search Tree | tree-dfs / bst-bounds | 5 | 2026-12-26 | Strong | 3 | No |
| calculate-tilt-solved.md | Calculate Tilt | tree-dfs / post-order-global | 5 | 2026-12-26 | Strong | 3 | No |
| longest-substring-without-repeating-characters-solved.md | Longest Substring Without Repeating Characters | sliding-window / variable-window | 4 | 2026-11-26 | Strong | 4 | No |
| diameter-of-binary-tree-solved.md | Diameter of Binary Tree | tree-dfs / post-order-global | 4 | 2026-11-25 | Strong | 4 | No |
| graph-valid-tree-solved.md | Graph Valid Tree | graph-dfs / cycle-undirected | 4 | 2026-11-25 | Strong | 3 | No |
| maximum-width-of-binary-tree-solved.md | Maximum Width of Binary Tree | bfs / level-order-index | 5 | 2026-12-26 | Strong | 3 | No |
| minimum-knight-moves-solved.md | Minimum Knight Moves | bfs / shortest-path-implicit-graph | 4 | 2026-11-26 | Strong | 4 | No |
| path-sum-ii-solved.md | Path Sum II | tree-dfs / backtracking-path | 4 | 2026-11-24 | Strong | 2 | No |
| subsets-solved.md | Subsets | backtracking / subsets-take-skip | 4 | 2026-11-28 | Strong | 3 | No |
| course-schedule-solved.md | Course Schedule | graph-bfs / topological-sort-kahn | 4 | 2026-12-09 | Strong | 3 | No |
| palindrome-linked-list-solved.md | Palindrome Linked List | linked-list / reverse-half | 4 | 2026-11-25 | Strong | 2 | No |
| word-search-solved.md | Word Search | backtracking / grid-search | 3 | 2026-11-24 | Strong | 4 | No |
| decode-ways-solved.md | Decode Ways | dp-1d / count-ways-last-piece | 4 | 2026-12-09 | Strong | 3 | No |
| unique-paths-solved.md | Unique Paths | dp-2d / grid-paths-count | 3 | 2026-11-23 | Okay | 2 | No |
| valid-triangle-number-solved.md | Valid Triangle Number | two-pointer / fix-largest-count-pairs | 4 | 2026-12-09 | Strong | 3 | No |
| search-in-rotated-sorted-array-solved.md | Search in Rotated Sorted Array | binary-search / rotated-array | 4 | 2026-11-28 | Strong | 2 | No |
| network-delay-time-solved.md | Network Delay Time | dijkstra / broadcast-time-max-dist | 4 | 2026-11-28 | Strong | 2 | No |
| cheapest-flights-within-k-stops-solved.md | Cheapest Flights Within K Stops | dijkstra / k-stops-bfs-levels | 3 | 2026-12-09 | Strong | 5 | No |
| maximal-square-solved.md | Maximal Square | dp-2d / largest-square-bottom-right | 4 | 2026-12-09 | Strong | 2 | No |
| longest-increasing-subsequence-solved.md | Longest Increasing Subsequence | dp-2d / take-skip-prev-index | 4 | 2026-12-09 | Strong | 2 | No |
| generate-parentheses-solved.md | Generate Parentheses | backtracking / constraint-pruned-build | 3 | 2026-11-24 | Strong | 3 | No |
| word-break-solved.md | Word Break | dp-1d / partition-dict-existence | 3 | 2026-11-29 | Strong | 3 | No |
| split-array-largest-sum-solved.md | Split Array Largest Sum | binary-search / search-on-answer-greedy-pack | 4 | 2026-12-09 | Strong | 2 | No |
| path-with-minimum-effort-solved.md | Path With Minimum Effort | dijkstra / bottleneck-max-edge | 4 | 2026-12-09 | Strong | 2 | No |
| best-time-to-buy-and-sell-stock-solved.md | Best Time to Buy and Sell Stock | greedy / running-min | 4 | 2026-12-19 | Strong | 2 | No |
| maximum-profit-in-job-scheduling-solved.md | Maximum Profit in Job Scheduling | dp-2d / take-skip-prev-index-sorted-intervals | 3 | 2026-12-09 | Strong | 3 | No |
| subset-sum-equals-target-solved.md | Subset Sum Equals Target | dp-2d / subset-sum-take-skip-target | 4 | 2026-12-13 | Strong | 2 | No |
| longest-common-subsequence-solved.md | Longest Common Subsequence | dp-2d / two-string-match-skip-lcs | 4 | 2026-12-13 | Strong | 2 | No |
| longest-repeating-character-replacement-solved.md | Longest Repeating Character Replacement | sliding-window / non-shrinking-window-max-freq | 4 | 2026-12-13 | Strong | 2 | No |
| count-subsets-with-sum-k-solved.md | Count Subsets with Sum K | dp-2d / count-subsets-take-skip-target | 3 | 2026-11-29 | Strong | 1 | No |
| non-overlapping-intervals-solved.md | Non-Overlapping Intervals | intervals / greedy-sort-by-end | 3 | 2026-12-09 | Strong | 2 | No |
| employee-free-time-solved.md | Employee Free Time | intervals / merge-then-gap | 3 | 2026-12-09 | Strong | 1 | No |
| trapping-rain-water-solved.md | Trapping Rain Water | two-pointer / running-max-smaller-side | 2 | 2026-11-26 | Strong | 1 | No |
| largest-rectangle-in-histogram-solved.md | Largest Rectangle in Histogram | monotonic-stack / prev-next-smaller-boundaries | 2 | 2026-11-30 | Strong | 1 | No |
| meeting-rooms-ii-solved.md | Meeting Rooms II | intervals / min-heap-of-end-times | 2 | 2026-11-30 | Strong | 1 | No |
| merge-k-sorted-lists-solved.md | Merge K Sorted Lists | heap / k-way-merge | 2 | 2026-11-23 | — | 0 | No |
| paint-house-solved.md | Paint House | dp-1d / last-choice-state | 2 | 2026-11-27 | — | 0 | No |
| paint-house-ii-solved.md | Paint House II | dp-1d / last-choice-state-prefix-suffix-min | 1 | 2026-11-28 | — | 0 | No |
| gas-station-solved.md | Gas Station | greedy / reset-start-on-negative-run | 1 | 2026-11-29 | — | 0 | No |
