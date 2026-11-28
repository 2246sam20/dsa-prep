# Paint House II — Hard
Problem Link: https://www.hellointerview.com/learn/code/dynamic-programming/paint-house-ii (LeetCode: https://leetcode.com/problems/paint-house-ii/)
Solved Date: 2026-11-27
Pattern Tag: dp-1d / last-choice-state-prefix-suffix-min
Time Spent: 138 min — wall-clock approx · target 45 min · ⚠️ over

## SRS Tracking
- Stage: 1
- Review Date: 2026-11-28
- Last Rating: —
- Review Count: 0
- Graduated: No

---

# Real World Analogy
For each paint can you might use on today's house, you need the cheapest history that ended in any *other* can. Instead of re-checking the whole shelf each time, note the cheapest can to the left and to the right of each position once.

## Recognition
- Recognition cue: "No two neighboring houses can have the same color. Return the minimum cost" with k colors, plus "Can you solve this in O(n × k) time?"
- Confusable with: greedy (cheapest color per house) — ruled out because a cheap pick can force an expensive neighbor. Paint House I — there k = 3, so the inner loop is constant; here k is the thing to optimize.

## Core Insight
Every `last` takes the min over the same values minus one index, so precompute the min strictly left and strictly right of each index: `dp[i][last] = min(P[last], S[last])`.

## Approach
State `dp[i][last]` = min cost for houses `0..i` when house `i+1` has color `last`. For each row build `val[j] = costs[i][j] + dp[i-1][j]`, then fill every `last` in O(1) from the strict prefix and suffix mins of `val`.

## Mental Model

╔══════════════════════════════════════════╦══════════════════════════════════════════════════════╗
║ Decision                                 ║ Why                                                  ║
╠══════════════════════════════════════════╬══════════════════════════════════════════════════════╣
║ State = (i, color of house i+1)          ║ Only the neighbor's color constrains the rest        ║
║ val[j] = costs[i][j] + dp[i-1][j]        ║ Same candidate list shared by every last             ║
║ P / S strictly left / right              ║ Excludes index last; INT_MAX ends need no bounds ifs ║
║ n == 0 → 0, checked first                ║ costs[0] does not exist                              ║
║ n > 1 and k == 1 → -1                    ║ No valid painting (confirm return value)             ║
║ Extra column last = k in dp[0]           ║ "Excludes nothing"; handles n == 1, k == 1           ║
╚══════════════════════════════════════════╩══════════════════════════════════════════════════════╝

## Pseudocode
```
if n == 0: return 0
if n > 1 and k == 1: return -1
dp[0][last] = min(costs[0][j] for j != last), last in 0..k
for i in 1..n-1:
  val[j] = costs[i][j] + dp[i-1][j]
  P[j] = min(val[0..j-1]);  S[j] = min(val[j+1..k-1])
  dp[i][last] = min(P[last], S[last])
return min(dp[n-1])
```

## Complexity

### Time: O(nk + k²) as written, O(nk) possible

╔═══════════════════════╦════════════════╦══════════════════════════════════════════════╗
║ Component             ║ Cost           ║ Why                                          ║
╠═══════════════════════╬════════════════╬══════════════════════════════════════════════╣
║ dp[0] init            ║ O(k²)          ║ k+1 values of last × k colors                ║
║ Main loop             ║ O(nk)          ║ val, P, S, combine are each O(k) per row     ║
║ Total                 ║ O(nk + k²)     ║ prefix/suffix on costs[0] removes the k²     ║
╚═══════════════════════╩════════════════╩══════════════════════════════════════════════╝

### Space: O(nk), reducible to O(k)

╔══════════════════╦══════════╦══════════════════════════════════════════════╗
║ Structure        ║ Size     ║ Why                                          ║
╠══════════════════╬══════════╬══════════════════════════════════════════════╣
║ dp table         ║ O(nk)    ║ n × (k+1); only the previous row is needed   ║
║ val, P, S        ║ O(k)     ║ rebuilt per row                              ║
╚══════════════════╩══════════╩══════════════════════════════════════════════╝

### Why Optimal
All n·k costs must be read, so O(nk) is the lower bound.

╔══════════════════════╦══════════════╦════════════════════════════════════════════╗
║ Algorithm / Approach ║ Time         ║ Note                                       ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ Prefix/suffix min    ║ O(nk)        ║ after fixing the dp[0] init                ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ Memo, inner k loop   ║ O(nk²)       ║ first approach in session                  ║
╚══════════════════════╩══════════════╩════════════════════════════════════════════╝

## Watch Out For
- Strict prefix reads the neighbor: `P[i] = min(P[i-1], arr[i-1])`, `S[i] = min(S[i+1], arr[i+1])`. Using `arr[i]` passes both examples and fails `[[5,8],[6,3],[5,9]]` (17 vs 13).
- `n == 0` and `k == 1` are both inside the constraints.
- With `k == 1`, an unguarded `cost + INT_MAX` overflows.
- The first-row init hides an O(k²) term.

## Dry Run
`costs = [[4,2,8],[7,1,5],[3,9,6]]`
- i=0: dp[0] = [2,4,2]
- i=1: val = [9,5,7], P = [∞,9,5], S = [5,7,∞], dp[1] = [5,7,5]
- i=2: val = [8,16,11], P = [∞,8,8], S = [11,11,∞], dp[2] = [11,8,8]
- min = **8**

## Solution (session)
```cpp
class Solution {
public:
    vector<int> calPrefix(vector<int>& arr) {
        int n = arr.size();
        vector<int> prefix(n, INT_MAX);
        for (int i = 1; i < n; i++) prefix[i] = min(prefix[i-1], arr[i-1]);
        return prefix;
    }

    vector<int> calSuffix(vector<int>& arr) {
        int n = arr.size();
        vector<int> suffix(n, INT_MAX);
        for (int i = n-2; i >= 0; i--) suffix[i] = min(suffix[i+1], arr[i+1]);
        return suffix;
    }

    int min_cost_ii(vector<vector<int>>& costs) {
        int n = costs.size();
        if (n == 0) return 0;
        int k = costs[0].size();
        if (n > 1 && k == 1) return -1;

        vector<vector<int>> dp(n, vector<int>(k+1, INT_MAX));
        for (int last = 0; last <= k; last++) {
            int cost = INT_MAX;
            for (int j = 0; j < k; j++)
                if (j != last) cost = min(cost, costs[0][j]);
            dp[0][last] = cost;
        }

        for (int i = 1; i < n; i++) {
            vector<int> val(k, INT_MAX);
            for (int j = 0; j < k; j++) val[j] = costs[i][j] + dp[i-1][j];
            vector<int> P = calPrefix(val);
            vector<int> S = calSuffix(val);
            for (int last = 0; last < k; last++) dp[i][last] = min(P[last], S[last]);
        }
        return *min_element(dp[n-1].begin(), dp[n-1].end());
    }
};
```

## Boiler Plate Template
"Best over all other choices" in O(k) — O(nk) time, O(k) space. Cleanup version, not written in session. Here `val[j]` = min cost with the current house painted `j`.
```cpp
vector<int> minExceptSelf(const vector<int>& v) {
    int k = v.size();
    vector<int> out(k, INT_MAX);
    for (int j = 0, run = INT_MAX; j < k; j++) { out[j] = run; run = min(run, v[j]); }                 // strict left
    for (int j = k - 1, run = INT_MAX; j >= 0; j--) { out[j] = min(out[j], run); run = min(run, v[j]); } // strict right
    return out;
}

int minCost(const vector<vector<int>>& costs) {
    if (costs.empty()) return 0;
    int n = costs.size(), k = costs[0].size();
    if (n > 1 && k == 1) return -1;
    vector<int> val = costs[0];
    for (int i = 1; i < n; i++) {
        vector<int> best = minExceptSelf(val);
        for (int j = 0; j < k; j++) val[j] = costs[i][j] + best[j];
    }
    return *min_element(val.begin(), val.end());
}
```
