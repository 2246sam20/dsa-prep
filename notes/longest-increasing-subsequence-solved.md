# Longest Increasing Subsequence — Medium
Problem Link: https://leetcode.com/problems/longest-increasing-subsequence/ (HelloInterview: https://www.hellointerview.com/learn/code/dynamic-programming/longest-increasing-subsequence)
Solved Date: 2026-10-29
Pattern Tag: dp-2d / take-skip-prev-index
Time Spent: 40 min — focus time (user-reported; wall-clock not usable, session idle overnight) · target 30 min · ⚠️ over

## SRS Tracking
- Stage: 4
- Review Date: 2026-12-09
- Last Rating: Strong
- Review Count: 2
- Graduated: No

---

# Real World Analogy
Climbing a staircase of stepping stones, only ever stepping onto a stone taller than the one you stand on. At each stone you choose: step on it or walk past. What you can do next depends only on the height of the last stone you stood on, not on how you got there.

## Core Insight
Greedy fails (you can't know locally whether taking a number helps), but the future depends only on **(next index, index of the last taken element)** — so take/skip over that pair has optimal substructure and overlapping subproblems.

## Approach
Define `f(i, prev)` = LIS length using elements from index `i` onward, given the last taken element is at `prev` (`-1` = nothing taken yet). `skip = f(i+1, prev)`; `take = 1 + f(i+1, i)` only if `prev == -1` or `nums[i] > nums[prev]`. Answer `f(0, -1)`. Bottom-up: shift `prev` by +1 so index 0 means "none".

## Mental Model

╔══════════════════════════════════════════╦══════════════════════════════════════════════════════╗
║ Decision                                 ║ Why                                                  ║
╠══════════════════════════════════════════╬══════════════════════════════════════════════════════╣
║ Not greedy                               ║ Taking/skipping a value can't be judged locally      ║
║ State = (i, prev index)                  ║ Next choice needs only the last taken value          ║
║ Store prev as an INDEX, not a value      ║ Index is bounded (0..n) → table-able                 ║
║ take only if nums[i] > nums[prev]        ║ Strictly increasing: equal values don't chain        ║
║ take → f(i+1, i)  /  skip → f(i+1, prev) ║ Taking moves prev to i; skipping keeps it            ║
║ Base: i == n → 0                         ║ No elements left                                     ║
║ Same (i, prev) reached from many parents ║ e.g. f(2,1) from both f(1,0) and f(1,-1) → memoize   ║
╚══════════════════════════════════════════╩══════════════════════════════════════════════════════╝

## Pseudocode
```
dp = (n+1) x (n+1) zeros          // prev shifted: 0 = none, k = index k-1
for i = n-1 down to 0:
  for prev = i down to 0:         // prev can only be < i  (shifted ≤ i)
    take = 0
    if prev == 0 or nums[i] > nums[prev-1]:
      take = 1 + dp[i+1][i+1]     // new prev = i  → shifted i+1
    notTake = dp[i+1][prev]
    dp[i][prev] = max(take, notTake)
return dp[0][0]
```

## Complexity

### Time: O(n²)

╔═══════════════════════╦════════════════╦══════════════════════════════════════════════╗
║ Component             ║ Cost           ║ Why                                          ║
╠═══════════════════════╬════════════════╬══════════════════════════════════════════════╣
║ States (i, prev)      ║ ~n²/2          ║ i in 0..n-1, prev in 0..i                    ║
║ Work per state        ║ O(1)           ║ one compare, one max                         ║
║ Total                 ║ O(n²)          ║ states × O(1)                                ║
╚═══════════════════════╩════════════════╩══════════════════════════════════════════════╝

### Space: O(n²)  (improvable to O(n))

╔══════════════════╦══════════╦══════════════════════════════════════════════╗
║ Structure        ║ Size     ║ Why                                          ║
╠══════════════════╬══════════╬══════════════════════════════════════════════╣
║ dp table         ║ O(n²)    ║ (n+1)×(n+1) ints                             ║
║ rolling row      ║ O(n)     ║ row i reads only row i+1                     ║
╚══════════════════╩══════════╩══════════════════════════════════════════════╝

### Why Optimal
O(n²) is the standard DP; the true optimum is O(n log n) via the "tails" array + binary search (patience sorting), which this state formulation does not reach.

╔══════════════════════╦══════════════╦════════════════════════════════════════════╗
║ Algorithm / Approach ║ Time         ║ Note                                       ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ This solution        ║ O(n²)        ║ O(n²) space; (i, prev) take/skip           ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ Brute force          ║ O(2ⁿ)        ║ all subsequences                           ║
║ dp[i] = LIS ending i ║ O(n²)        ║ O(n) space; simpler state                  ║
║ tails + binary search║ O(n log n)   ║ not solved yet — know it for follow-ups    ║
╚══════════════════════╩══════════════╩════════════════════════════════════════════╝

## Watch Out For
- Strict `>`: `[7,7,7]` → 1, equal values must not chain.
- Bottom-up needs `prev` shifted by +1 (0 = none); take goes to `dp[i+1][i+1]`, not `dp[i+1][i]`.
- Loop `prev` only up to `i` — a later `prev` is unreachable at index `i`.
- Memoize on index `prev`, never on the value (value range is not bounded to the table).
- Answer is `dp[0][0]` (nothing taken), not a max over the table.
- Single element → 1; strictly decreasing → 1.

## Dry Run
`nums = [2, 5, 3, 7]`, `f(i, prev)`; `prev = -1` means none.
```
f(4,*) = 0
f(3,-1)=1  f(3,0)=1  f(3,1)=1  f(3,2)=1         (7 beats 2, 5, 3 alike)
f(2,1)  = 1   (3 < 5 skip → f(3,1))
f(2,0)  = max(1+f(3,2)=2, f(3,0)=1) = 2
f(2,-1) = max(1+f(3,2)=2, f(3,-1)=1) = 2
f(1,0)  = max(1+f(2,1)=2, f(2,0)=2) = 2
f(1,-1) = max(1+f(2,1)=2, f(2,-1)=2) = 2
f(0,-1) = max(1+f(1,0)=3, f(1,-1)=2) = 3        (2→5→7 or 2→3→7)
```
`f(2,1)` is reached from both `f(1,0)` and `f(1,-1)` — the overlap.

## Boiler Plate Template
Take/skip over (index, last-taken index) — subsequence DP with an ordering gate:
```cpp
// top-down
int f(int i, int prev, vector<int>& a, vector<vector<int>>& memo) {
    if (i == (int)a.size()) return 0;
    int& r = memo[i][prev + 1];                    // prev = -1 → slot 0
    if (r != -1) return r;
    int take = 0;
    if (prev == -1 || a[i] > a[prev]) take = 1 + f(i + 1, i, a, memo);
    return r = max(take, f(i + 1, prev, a, memo));
}
// call: memo(n, vector<int>(n + 1, -1)); f(0, -1, a, memo)

// bottom-up (this solve): prev shifted by +1
vector<vector<int>> dp(n + 1, vector<int>(n + 1, 0));
for (int i = n - 1; i >= 0; i--)
    for (int prev = i; prev >= 0; prev--) {
        int take = 0;
        if (prev == 0 || a[i] > a[prev - 1]) take = 1 + dp[i + 1][i + 1];
        dp[i][prev] = max(take, dp[i + 1][prev]);
    }
return dp[0][0];

// reference only (not yet solved): O(n log n) tails array
vector<int> t;
for (int x : a) {
    auto it = lower_bound(t.begin(), t.end(), x);  // lower_bound → strict increase
    if (it == t.end()) t.push_back(x); else *it = x;
}
return t.size();
```
