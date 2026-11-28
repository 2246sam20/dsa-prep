# Paint House — Medium
Problem Link: https://www.hellointerview.com/learn/code/dynamic-programming/paint-house (LeetCode: https://leetcode.com/problems/paint-house/)
Solved Date: 2026-11-24
Pattern Tag: dp-1d / last-choice-state
Time Spent: 22 min — wall-clock approx · target 30 min · ✅ under

## SRS Tracking
- Stage: 2
- Review Date: 2026-11-27
- Last Rating: —
- Review Count: 0
- Graduated: No

---

# Real World Analogy
A painter walks down a street with three paint cans. Which colors are allowed at house i depends only on the color just used on its neighbor — so "cheapest remaining plan" is a function of (house, neighbor's color), not of the whole history.

## Recognition
- Recognition cue: "No two neighboring houses can have the same color. Return the minimum cost" — a min over choices where each choice is constrained only by the adjacent one.
- Confusable with: greedy (cheapest color per house) — ruled out because the cheap pick can force an expensive pick next door. Also House Robber (skip/take) — here every house is painted, only the *color* is constrained.

## Core Insight
Greedy fails because choices couple adjacent houses; so define `f(i, prev)` = min cost to paint houses `0..i` when house `i+1` has color `prev`. Only 3 (+1 sentinel) values of `prev` exist, so only ~3n distinct states.

## Approach
Recurse from the last house backward. At house `i`, try every color `j != prev`, add its cost, recurse on `i-1` with `prev = j`, take the min. Base case at house 0 is the cheapest allowed color. Cache on `(i, prev)`; a sentinel `prev = 3` (matches no color) lets the first call try all three.

## Mental Model

╔══════════════════════════════════════════╦══════════════════════════════════════════════════════╗
║ Decision                                 ║ Why                                                  ║
╠══════════════════════════════════════════╬══════════════════════════════════════════════════════╣
║ Reject greedy                            ║ Local min can force a costly color on the neighbor   ║
║ State = (i, prev color)                  ║ Rest of the street depends only on neighbor's color  ║
║ Try j in 0..2, skip j == prev            ║ Enforces the no-same-color-adjacent rule             ║
║ Base i == 0: min over j != prev          ║ No further house to constrain; just respect prev     ║
║ Sentinel prev = 3 (or -1)                ║ Matches no color → all 3 open on first call          ║
║ dp[n][4] (4th column for sentinel)       ║ Sentinel is a valid index; only the top call uses it ║
║ Memoize on (i, prev)                     ║ Same suffix cost reached from many color paths       ║
╚══════════════════════════════════════════╩══════════════════════════════════════════════════════╝

## Pseudocode
```
f(i, prev):
  if i == 0: return min(costs[0][j] for j != prev)
  if memo[i][prev] cached: return it
  best = INF
  for j in 0..2:
    if j != prev:
      best = min(best, costs[i][j] + f(i-1, j))
  return memo[i][prev] = best
answer = f(n-1, 3)          // 3 = "no previous color"
```

## Complexity

### Time: O(n)

╔═══════════════════════╦════════════════╦══════════════════════════════════════════════╗
║ Component             ║ Cost           ║ Why                                          ║
╠═══════════════════════╬════════════════╬══════════════════════════════════════════════╣
║ States                ║ O(n)           ║ n houses × 4 prev values (3 colors + sentinel) ║
║ Work per state        ║ O(1)           ║ loop of 3 colors, constant arithmetic        ║
║ Total                 ║ O(n)           ║ each state computed once, ~12n operations    ║
╚═══════════════════════╩════════════════╩══════════════════════════════════════════════╝

### Space: O(n)

╔══════════════════╦══════════╦══════════════════════════════════════════════╗
║ Structure        ║ Size     ║ Why                                          ║
╠══════════════════╬══════════╬══════════════════════════════════════════════╣
║ dp table         ║ O(n)     ║ n × 4 ints                                   ║
║ recursion stack  ║ O(n)     ║ f(n-1) → f(n-2) … f(0), n deep               ║
║ Total            ║ O(n)     ║ the two add, still linear                    ║
╚══════════════════╩══════════╩══════════════════════════════════════════════╝

### Why Optimal
Every house's costs must be read (Ω(n)), so O(n) time is optimal. Space can drop to O(1) with a bottom-up version that carries only the previous house's 3 values (not done in session).

╔══════════════════════╦══════════════╦════════════════════════════════════════════╗
║ Algorithm / Approach ║ Time         ║ Note                                       ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ This solution (memo) ║ O(n) / O(n)  ║ stack + table                              ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ Plain recursion      ║ O(3·2^(n-1)) ║ 3 choices first house, 2 after; no reuse   ║
║ Bottom-up, 3 vars    ║ O(n) / O(1)  ║ r,b,g = min cost ending in each color      ║
║ Greedy               ║ O(n)         ║ WRONG — local min breaks the neighbor rule ║
╚══════════════════════╩══════════════╩════════════════════════════════════════════╝

## Watch Out For
- Greedy fails: `[[4,1,9],[6,1,8],[2,7,3]]` greedy gives 10, optimal is 7.
- Sentinel must not collide with a color, and `dp` needs a column for it (width 4, not 3).
- `j == -1` check is redundant — `j != prev` alone covers the sentinel.
- Base case must still respect `prev` (not just take the global min of house 0).
- Constraint n ≥ 1, but keep the `n == 0` guard.

## Dry Run
`costs = [[4,1,9],[6,1,8],[2,7,3]]` (0=R, 1=B, 2=G), `f(2, sentinel)`:
- j=0 (cost 2) + f(1,0): j=1 → 1 + f(0,1)=4 → 5; j=2 → 8 + f(0,2)=1 → 9; f(1,0)=5 → **7**
- j=1 (cost 7) + f(1,1): j=0 → 6 + f(0,0)=1 → 7; j=2 → 8 + f(0,2)=1 → 9; f(1,1)=7 → 14
- j=2 (cost 3) + f(1,2): j=0 → 6 + f(0,0)=1 → 7; j=1 → 1 + f(0,1)=4 → 5; f(1,2)=5 → 8
- min(7, 14, 8) = **7** — Red(4) → Blue(1) → Red(2)

## Boiler Plate Template
Min cost over a row where each pick is constrained by the previous pick — state `(index, previous choice)` with a sentinel for "none":
```cpp
int cal(int ind, int prev, vector<vector<int>>& costs, vector<vector<int>>& dp) {
    if (ind == 0) {                                  // first house: respect prev only
        int ret = INT_MAX;
        for (int j = 0; j <= 2; j++)
            if (j != prev) ret = min(ret, costs[0][j]);
        return ret;
    }
    if (dp[ind][prev] != -1) return dp[ind][prev];
    int cost = INT_MAX;
    for (int j = 0; j <= 2; j++)
        if (j != prev)
            cost = min(cost, costs[ind][j] + cal(ind - 1, j, costs, dp));
    return dp[ind][prev] = cost;
}
// wrapper: vector<vector<int>> dp(n, vector<int>(4, -1));  // col 3 = sentinel
//          return cal(n - 1, 3, costs, dp);

// bottom-up O(1) space: keep r,b,g = min cost with last house in that color
//   nr = costs[i][0] + min(b,g); nb = costs[i][1] + min(r,g); ng = costs[i][2] + min(r,b)
```
