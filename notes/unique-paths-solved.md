# Unique Paths — Medium
Problem Link: https://leetcode.com/problems/unique-paths/ (HelloInterview: https://www.hellointerview.com/learn/code/dynamic-programming/unique-paths)
Solved Date: 2026-10-22
Pattern Tag: dp-2d / grid-paths-count
Time Spent: 14 min — wall-clock approx · target 30 min · ✅ under

## SRS Tracking
- Stage: 3
- Review Date: 2026-11-23
- Last Rating: Okay
- Review Count: 2
- Graduated: No

---

# Real World Analogy
Walking a city grid from the NW corner to the SE corner, east or south only. Every intersection is entered from the street to its north or its west, so the routes into it are the routes into those two neighbours added together.

## Recognition
- Recognition cue: "2d grid, total no of ways" — a grid where each cell is entered from a fixed set of neighbours and the question asks for a COUNT of paths.
- Confusable with: backtracking / path enumeration (not named in the 2026-11-13 review) — only the count is asked, not the paths, and routes share cells, so cache `f(i,j)` instead of enumerating.

## Core Insight
Every cell is reachable only from above or from the left, so `f(i,j) = f(i-1,j) + f(i,j-1)`; the first row and first column have exactly one path each.

## Approach
Define `f(i,j)` = number of ways to reach `(i,j)` from `(0,0)`. Seed row 0 and column 0 with 1, then fill row by row using the recurrence. The answer is `dp[m-1][n-1]`. Plain recursion recomputes shared cells, so memoize or go bottom-up.

## Mental Model

╔══════════════════════════════════════════╦══════════════════════════════════════════════════════╗
║ Decision                                 ║ Why                                                  ║
╠══════════════════════════════════════════╬══════════════════════════════════════════════════════╣
║ State = cell (i,j)                       ║ Only the destination matters, not the path taken     ║
║ Sum of above + left                      ║ Moves are only R/D, so those are the only 2 entries  ║
║ Row 0 / col 0 = 1                        ║ Only one straight line reaches them                  ║
║ Counting, not optimizing                 ║ Overlapping subproblems justify caching; no min/max  ║
║ Row i needs only row i-1                 ║ Collapse table to one row: dp[j] += dp[j-1]          ║
╚══════════════════════════════════════════╩══════════════════════════════════════════════════════╝

## Pseudocode
```
dp = m x n table
dp[i][0] = 1 for all i
dp[0][j] = 1 for all j
for i in 1..m-1:
  for j in 1..n-1:
    dp[i][j] = dp[i-1][j] + dp[i][j-1]
return dp[m-1][n-1]
```

## Complexity

### Time: O(m·n)

╔═══════════════════════╦════════════════╦══════════════════════════════════════════════╗
║ Component             ║ Cost           ║ Why                                          ║
╠═══════════════════════╬════════════════╬══════════════════════════════════════════════╣
║ Base-case init        ║ O(m + n)       ║ first row and first column                   ║
║ Fill                  ║ O(m·n)         ║ each interior cell computed once, O(1) each  ║
║ Total                 ║ O(m·n)         ║ one pass over the table                      ║
╚═══════════════════════╩════════════════╩══════════════════════════════════════════════╝

### Space: O(m·n)  (improvable to O(n))

╔══════════════════╦══════════╦══════════════════════════════════════════════╗
║ Structure        ║ Size     ║ Why                                          ║
╠══════════════════╬══════════╬══════════════════════════════════════════════╣
║ dp table         ║ O(m·n)   ║ one long long per cell                       ║
║ rolling 1D row   ║ O(n)     ║ row i depends only on row i-1 and left value ║
╚══════════════════╩══════════╩══════════════════════════════════════════════╝

### Why Optimal
The DP is polynomial and simple; the true minimum is the closed form C(m+n-2, m-1) in O(min(m,n)) time and O(1) space, but it is a counting trick that doesn't generalize (add obstacles and only the DP survives).

╔══════════════════════╦══════════════╦════════════════════════════════════════════╗
║ Algorithm / Approach ║ Time         ║ Note                                       ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ This solution (2D)   ║ O(m·n)       ║ O(m·n) space                               ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ Plain recursion      ║ O(2^(m+n))   ║ recomputes shared cells                    ║
║ Memoized recursion   ║ O(m·n)       ║ O(m·n) table + O(m+n) stack                ║
║ Rolling 1D row       ║ O(m·n)       ║ O(n) space, dp[j] += dp[j-1]               ║
║ Combinatorics        ║ O(min(m,n))  ║ C(m+n-2, m-1); watch overflow              ║
╚══════════════════════╩══════════════╩════════════════════════════════════════════╝

## Watch Out For
- Name the property correctly: **optimal** substructure + overlapping subproblems (said "suboptimal" this session).
- Base cases are row 0 AND column 0 — easy to write `dp[0][1]` twice and miss `dp[1][0]` in a hand dry run.
- `m = 1` or `n = 1` → answer 1 (fill loop never runs).
- 1D version: init the whole row to 1, loop `i` from 1, `j` from 1, `dp[j] += dp[j-1]` — `dp[j]` before the add is the cell above.
- Combinatorics: multiply then divide step by step in `long long` to avoid overflow and keep exact division.

## Dry Run
`m = 2, n = 3`:
```
base:   1 1 1       fill:  1 1 1
        1 . .              1 2 3
dp[1][1] = dp[0][1] + dp[1][0] = 2
dp[1][2] = dp[0][2] + dp[1][1] = 1 + 2 = 3   → answer 3
```
`m = 3, n = 7` → 28 (= C(8,2)).

## Boiler Plate Template
Count monotone paths in a grid where each cell comes from a fixed set of predecessors:
```cpp
// 2D table
int uniquePaths(int m, int n) {
    vector<vector<long long>> dp(m, vector<long long>(n, 0));
    for (int i = 0; i < m; i++) dp[i][0] = 1;       // first column
    for (int j = 0; j < n; j++) dp[0][j] = 1;       // first row
    for (int i = 1; i < m; i++)
        for (int j = 1; j < n; j++)
            dp[i][j] = dp[i - 1][j] + dp[i][j - 1]; // above + left
    return dp[m - 1][n - 1];
}

// O(n) space: dp[j] holds the cell above until overwritten
vector<long long> dp(n, 1);
for (int i = 1; i < m; i++)
    for (int j = 1; j < n; j++)
        dp[j] += dp[j - 1];                          // above (old dp[j]) + left
return dp[n - 1];
```
