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
| 3sum-solved.md | 3-Sum | two-pointer | 5 | 2026-11-13 | Strong | 2 | No |
| maximum-points-cards-solved.md | Maximum Points You Can Obtain from Cards | sliding-window | 4 | 2026-11-13 | Strong | 2 | No |
| maximum-sum-distinct-subarrays-length-k-solved.md | Maximum Sum of Distinct Subarrays With Length K | sliding-window | 4 | 2026-11-24 | Okay | 3 | No |
| can-attend-meetings-solved.md | Can Attend Meetings | intervals | 5 | 2026-12-04 | Strong | 2 | No |
| insert-interval-solved.md | Insert Interval | intervals | 5 | 2026-12-05 | Strong | 3 | No |
| daily-temperatures-solved.md | Daily Temperatures | monotonic-stack | 5 | 2026-12-04 | Strong | 2 | No |
| linked-list-cycle-solved.md | Linked List Cycle | two-pointer / fast-slow | 5 | 2026-12-11 | Strong | 3 | No |
| apple-harvest-solved.md | Apple Harvest (Koko Eating Bananas) | binary-search / search-on-answer | 5 | 2026-12-04 | Strong | 2 | No |
| k-closest-points-to-origin-solved.md | K Closest Points to Origin | heap | 5 | 2026-12-05 | Strong | 2 | No |
| validate-bst-solved.md | Validate Binary Search Tree | tree-dfs / bst-bounds | 4 | 2026-11-13 | Strong | 2 | No |
| calculate-tilt-solved.md | Calculate Tilt | tree-dfs / post-order-global | 4 | 2026-11-14 | Strong | 2 | No |
| longest-substring-without-repeating-characters-solved.md | Longest Substring Without Repeating Characters | sliding-window / variable-window | 4 | 2026-11-26 | Strong | 4 | No |
| diameter-of-binary-tree-solved.md | Diameter of Binary Tree | tree-dfs / post-order-global | 4 | 2026-11-25 | Strong | 4 | No |
| graph-valid-tree-solved.md | Graph Valid Tree | graph-dfs / cycle-undirected | 4 | 2026-11-25 | Strong | 3 | No |
| maximum-width-of-binary-tree-solved.md | Maximum Width of Binary Tree | bfs / level-order-index | 4 | 2026-11-14 | Strong | 2 | No |
| minimum-knight-moves-solved.md | Minimum Knight Moves | bfs / shortest-path-implicit-graph | 4 | 2026-11-26 | Strong | 4 | No |
| path-sum-ii-solved.md | Path Sum II | tree-dfs / backtracking-path | 4 | 2026-11-24 | Strong | 2 | No |
| subsets-solved.md | Subsets | backtracking / subsets-take-skip | 3 | 2026-11-07 | Strong | 2 | No |
| course-schedule-solved.md | Course Schedule | graph-bfs / topological-sort-kahn | 3 | 2026-11-19 | Okay | 2 | No |
| palindrome-linked-list-solved.md | Palindrome Linked List | linked-list / reverse-half | 4 | 2026-11-25 | Strong | 2 | No |
| word-search-solved.md | Word Search | backtracking / grid-search | 2 | 2026-11-13 | Strong | 3 | No |
| decode-ways-solved.md | Decode Ways | dp-1d / count-ways-last-piece | 3 | 2026-11-14 | Strong | 2 | No |
| unique-paths-solved.md | Unique Paths | dp-2d / grid-paths-count | 3 | 2026-11-05 | Strong | 1 | No |
| valid-triangle-number-solved.md | Valid Triangle Number | two-pointer / fix-largest-count-pairs | 3 | 2026-11-14 | Strong | 2 | No |
| search-in-rotated-sorted-array-solved.md | Search in Rotated Sorted Array | binary-search / rotated-array | 3 | 2026-11-05 | Strong | 1 | No |
| network-delay-time-solved.md | Network Delay Time | dijkstra / broadcast-time-max-dist | 3 | 2026-11-07 | Strong | 1 | No |
| cheapest-flights-within-k-stops-solved.md | Cheapest Flights Within K Stops | dijkstra / k-stops-bfs-levels | 2 | 2026-11-12 | Strong | 3 | No |
| maximal-square-solved.md | Maximal Square | dp-2d / largest-square-bottom-right | 3 | 2026-11-11 | Strong | 1 | No |
| longest-increasing-subsequence-solved.md | Longest Increasing Subsequence | dp-2d / take-skip-prev-index | 3 | 2026-11-11 | Strong | 1 | No |
| generate-parentheses-solved.md | Generate Parentheses | backtracking / constraint-pruned-build | 2 | 2026-11-13 | Strong | 2 | No |
| word-break-solved.md | Word Break | dp-1d / partition-dict-existence | 2 | 2026-11-09 | Okay | 1 | No |
| split-array-largest-sum-solved.md | Split Array Largest Sum | binary-search / search-on-answer-greedy-pack | 3 | 2026-11-11 | Strong | 1 | No |
| path-with-minimum-effort-solved.md | Path With Minimum Effort | dijkstra / bottleneck-max-edge | 2 | 2026-11-07 | — | 0 | No |
| best-time-to-buy-and-sell-stock-solved.md | Best Time to Buy and Sell Stock | greedy / running-min | 2 | 2026-11-07 | — | 0 | No |
| maximum-profit-in-job-scheduling-solved.md | Maximum Profit in Job Scheduling | dp-2d / take-skip-prev-index-sorted-intervals | 1 | 2026-11-12 | Okay | 1 | No |
| subset-sum-equals-target-solved.md | Subset Sum Equals Target | dp-2d / subset-sum-take-skip-target | 2 | 2026-11-08 | — | 0 | No |
| longest-common-subsequence-solved.md | Longest Common Subsequence | dp-2d / two-string-match-skip-lcs | 2 | 2026-11-10 | — | 0 | No |
| longest-repeating-character-replacement-solved.md | Longest Repeating Character Replacement | sliding-window / non-shrinking-window-max-freq | 2 | 2026-11-11 | — | 0 | No |
| count-subsets-with-sum-k-solved.md | Count Subsets with Sum K | dp-2d / count-subsets-take-skip-target | 2 | 2026-11-14 | — | 0 | No |
| non-overlapping-intervals-solved.md | Non-Overlapping Intervals | intervals / greedy-sort-by-end | 1 | 2026-11-13 | — | 0 | No |
