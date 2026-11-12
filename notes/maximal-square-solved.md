# Maximal Square — Medium
Problem Link: https://leetcode.com/problems/maximal-square/ (HelloInterview: https://www.hellointerview.com/learn/code/dynamic-programming/maximal-square)
Solved Date: 2026-10-28
Pattern Tag: dp-2d / largest-square-bottom-right
Time Spent: 40 min — focus time (user-reported; wall-clock 116 min incl. breaks) · target 30 min · ⚠️ over

## SRS Tracking
- Stage: 3
- Review Date: 2026-11-11
- Last Rating: Strong
- Review Count: 1
- Graduated: No

---

# Real World Analogy
Laying square tiles from the bottom-right corner back toward the top-left: the biggest square you can end on this tile is limited by the *shortest* of the three directions behind it (above, left, diagonal). One short side collapses the whole square.

## Core Insight
`f(i,j)` = side of the largest all-1s square whose bottom-right corner is `(i,j)`; it extends the **smallest** of its three neighbours by 1, because the weakest direction is the bottleneck.

## Approach
Define `f(i,j)` as above. If the cell is 0, `f = 0`; otherwise `f = 1 + min(above, left, diagonal)`. Pad `dp` with a zero row and column so edge cells need no special case. Track the max side across all cells (the answer is **not** the corner cell) and return `max_side²`.

## Mental Model

╔══════════════════════════════════════════╦══════════════════════════════════════════════════════╗
║ Decision                                 ║ Why                                                  ║
╠══════════════════════════════════════════╬══════════════════════════════════════════════════════╣
║ State = bottom-right corner (i,j)        ║ Every square has exactly one bottom-right corner     ║
║ f = side length (not area)               ║ Side composes by +1; area does not                   ║
║ min of 3 neighbours, +1                  ║ Above/left give the arms, diagonal gives the interior║
║ Neighbours need NOT be equal             ║ Smallest one limits the square (3,3,2 → 3, not 4)    ║
║ Cell = 0 → f = 0                         ║ A 0 cannot be inside any square                      ║
║ Answer = max over all cells, then side²  ║ Largest square can end anywhere, not at (n-1,m-1)    ║
║ Pad with zero row/col                    ║ Edge cells read 0 neighbours → get 1 for free        ║
╚══════════════════════════════════════════╩══════════════════════════════════════════════════════╝

## Pseudocode
```
dp = (n+1) x (m+1) zeros
max_side = 0
for i in 1..n:
  for j in 1..m:
    if matrix[i-1][j-1] == 1:
      dp[i][j] = 1 + min(dp[i-1][j], dp[i][j-1], dp[i-1][j-1])
      max_side = max(max_side, dp[i][j])
return max_side * max_side
```

## Complexity

### Time: O(n·m)

╔═══════════════════════╦════════════════╦══════════════════════════════════════════════╗
║ Component             ║ Cost           ║ Why                                          ║
╠═══════════════════════╬════════════════╬══════════════════════════════════════════════╣
║ Fill                  ║ O(n·m)         ║ each cell visited once, O(1) min of 3        ║
║ Total                 ║ O(n·m)         ║ one pass                                     ║
╚═══════════════════════╩════════════════╩══════════════════════════════════════════════╝

### Space: O(n·m)  (improvable to O(m))

╔══════════════════╦══════════╦══════════════════════════════════════════════╗
║ Structure        ║ Size     ║ Why                                          ║
╠══════════════════╬══════════╬══════════════════════════════════════════════╣
║ dp table         ║ O(n·m)   ║ one int per cell (+1 pad row/col)            ║
║ rolling 1D row   ║ O(m)     ║ row i needs only row i-1 + left + saved diag ║
╚══════════════════╩══════════╩══════════════════════════════════════════════╝

### Why Optimal
Every cell must be inspected at least once (a single 1 anywhere can change the answer), so Ω(n·m) time is a floor; only the space can shrink.

╔══════════════════════╦══════════════╦════════════════════════════════════════════╗
║ Algorithm / Approach ║ Time         ║ Note                                       ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ This solution (2D)   ║ O(n·m)       ║ O(n·m) space                               ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ Brute force          ║ O((nm)·min)² ║ try every corner, grow side, verify        ║
║ Memoized top-down    ║ O(n·m)       ║ f from top-left corner; take max over all  ║
║ Rolling 1D row       ║ O(n·m)       ║ O(m) space; save diagonal in a temp var    ║
╚══════════════════════╩══════════════╩════════════════════════════════════════════╝

## Watch Out For
- Transition: neighbours do **not** need to be equal — take the **min** of the three, then +1 (first attempt said "all equal", wrong).
- Return `max_side²`, not `dp[n][m]` — the best square need not touch the bottom-right corner.
- `dp` stores side length; square it only at the end.
- LeetCode gives `char` matrix (`'1'`), HelloInterview gives `int` — compare accordingly.
- Empty matrix / empty row → 0; all zeros → 0; single `1` → 1.
- 1D version: save the old `dp[j]` (the diagonal for the next column) *before* overwriting it.

## Dry Run
```
1 1 1        dp (padded rows/cols omitted)
1 1 0        1 1 1
1 1 1        1 2 0
             1 2 1
```
- `f(1,1) = 1 + min(1,1,1) = 2`
- `f(2,1) = 1 + min(f(1,1)=2, f(2,0)=1, f(1,0)=1) = 2`
- `f(2,2) = 1 + min(f(1,2)=0, f(2,1)=2, f(1,1)=2) = 1`  ← 0 neighbour caps it
- `max_side = 2` → answer `4`

## Boiler Plate Template
Largest square / rectangle-like shape ending at a cell, built from the 3 neighbours above/left/diagonal:
```cpp
int maximalSquare(vector<vector<int>>& g) {
    if (g.empty() || g[0].empty()) return 0;
    int n = g.size(), m = g[0].size(), best = 0;
    vector<vector<int>> dp(n + 1, vector<int>(m + 1, 0));   // zero pad
    for (int i = 1; i <= n; i++)
        for (int j = 1; j <= m; j++)
            if (g[i - 1][j - 1] == 1) {
                dp[i][j] = 1 + min({dp[i - 1][j], dp[i][j - 1], dp[i - 1][j - 1]});
                best = max(best, dp[i][j]);
            }
    return best * best;                                     // side -> area
}

// O(m) space: carry the diagonal in a temp
vector<int> dp(m + 1, 0);
for (int i = 1; i <= n; i++) {
    int diag = 0;                                           // dp[i-1][j-1]
    for (int j = 1; j <= m; j++) {
        int up = dp[j];                                     // dp[i-1][j], becomes next diag
        dp[j] = g[i - 1][j - 1] == 1 ? 1 + min({up, dp[j - 1], diag}) : 0;
        best = max(best, dp[j]);
        diag = up;
    }
}
```
