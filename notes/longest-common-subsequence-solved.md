# Longest Common Subsequence — Medium
Problem Link: https://takeuforward.org/practice/dsa/longest-common-subsequence (LeetCode: https://leetcode.com/problems/longest-common-subsequence/)
Solved Date: 2026-11-07
Pattern Tag: dp-2d / two-string-match-skip-lcs
Time Spent: 30 min — wall-clock approx · target 30 min · ✅ at limit

## SRS Tracking
- Stage: 3
- Review Date: 2026-11-20
- Last Rating: Strong
- Review Count: 1
- Graduated: No

---

# Real World Analogy
Comparing two playlists and counting how many songs appear in both in the same order: look at the last song of each. If they are the same song, it counts and you step back on both lists. If not, one of them cannot be part of the match, so drop the last song of either list and keep the better result.

## Core Insight
Compare the last characters: equal → they pair up (`1 + f(i-1, j-1)`); different → at least one is unused, so try dropping each (`max(f(i-1, j), f(i, j-1))`). Only `n × m` distinct `(i, j)` prefixes exist, so memoize.

## Approach
Define `f(i, j)` = LCS length of `s1[0..i]` and `s2[0..j]`; an empty prefix gives 0. Recurse from the ends. Cache each `(i, j)`, or go bottom-up with a `(n+1) × (m+1)` table where row/col 0 is the empty-prefix base case.

## Mental Model

╔══════════════════════════════════════════╦══════════════════════════════════════════════════════╗
║ Decision                                 ║ Why                                                  ║
╠══════════════════════════════════════════╬══════════════════════════════════════════════════════╣
║ State = (i, j) prefixes of both strings  ║ Answer depends only on the two prefixes              ║
║ Chars match → 1 + f(i-1, j-1)            ║ Pairing them is never worse; both are consumed       ║
║ Chars differ → max(skip s1[i], skip s2[j])║ Don't know which one is unused, so try both         ║
║ Base: i<0 or j<0 → 0                     ║ Empty string has no common characters                ║
║ Shift indices by 1 in the table          ║ Row/col 0 = empty prefix, avoids negative indices    ║
║ Memo uses -1 sentinel                    ║ 0 is a valid answer, so it can't mean "unvisited"    ║
║ Row i reads only row i-1 and itself      ║ Enables the O(min(n,m)) rolling-row optimisation     ║
╚══════════════════════════════════════════╩══════════════════════════════════════════════════════╝

## Pseudocode
```
f(i, j):
  if i < 0 or j < 0: return 0
  if memo[i][j] cached: return it
  if s1[i] == s2[j]:
    return memo[i][j] = 1 + f(i-1, j-1)
  return memo[i][j] = max(f(i-1, j), f(i, j-1))
answer = f(n-1, m-1)

bottom-up (shifted by 1):
  dp[0][*] = dp[*][0] = 0
  for i in 1..n:
    for j in 1..m:
      if s1[i-1] == s2[j-1]: dp[i][j] = 1 + dp[i-1][j-1]
      else:                  dp[i][j] = max(dp[i-1][j], dp[i][j-1])
  return dp[n][m]
```

## Complexity

### Time: O(n · m)

╔═══════════════════════╦════════════════╦══════════════════════════════════════════════╗
║ Component             ║ Cost           ║ Why                                          ║
╠═══════════════════════╬════════════════╬══════════════════════════════════════════════╣
║ States                ║ O(n · m)       ║ one per (i, j), each computed once           ║
║ Work per state        ║ O(1)           ║ one compare + at most two lookups            ║
║ Total                 ║ O(n · m)       ║ two nested loops (or memoized recursion)     ║
╚═══════════════════════╩════════════════╩══════════════════════════════════════════════╝

### Space: O(n · m) (table / memo) · O(min(n, m)) (rolling rows)

╔══════════════════╦════════════════╦══════════════════════════════════════════════╗
║ Structure        ║ Size           ║ Why                                          ║
╠══════════════════╬════════════════╬══════════════════════════════════════════════╣
║ memo / 2D table  ║ O(n · m)       ║ one cell per state                           ║
║ recursion stack  ║ O(n + m)       ║ memo version only; each call lowers i or j   ║
║                  ║                ║ (absorbed by the table term)                 ║
║ two rows         ║ O(min(n, m))   ║ row i reads only row i-1; keep prev + curr   ║
╚══════════════════╩════════════════╩══════════════════════════════════════════════╝

### Why Optimal
O(n · m) time is the standard bound; subquadratic LCS would break the Strong Exponential Time Hypothesis, so it is not expected to exist for general strings.

╔══════════════════════╦══════════════════╦════════════════════════════════════════════╗
║ Algorithm / Approach ║ Time             ║ Note                                       ║
╠══════════════════════╬══════════════════╬════════════════════════════════════════════╣
║ This solution        ║ O(n·m)           ║ O(n·m) space; O(min(n,m)) with 2 rows      ║
╠══════════════════════╬══════════════════╬════════════════════════════════════════════╣
║ Plain recursion      ║ O(2^(n+m))       ║ re-solves the same (i, j) pairs            ║
║ Hirschberg           ║ O(n·m)           ║ O(min) space AND recovers the string       ║
╚══════════════════════╩══════════════════╩════════════════════════════════════════════╝

## Watch Out For
- Memo sentinel must be -1, not 0: LCS = 0 is a real answer and would be recomputed.
- Table version reads `str[i-1]` / `str[j-1]`; mixing 0-indexed chars with 1-indexed dp is the classic off-by-one.
- Equal chars: go diagonal `f(i-1, j-1)` only. Don't also try the other two branches.
- Subsequence ≠ substring: a mismatch does NOT reset the count to 0.
- Returns the LENGTH only; to get the string, walk back through the table from `dp[n][m]`.
- Rolling-row version must read `prev[j-1]` (diagonal) before overwriting it.

## Dry Run
`s1 = "mnop"`, `s2 = "mnq"`:
```
f(3,2) p≠q → max(f(2,2), f(3,1))
 f(2,2) o≠q → max(f(1,2), f(2,1))
  f(1,2) n≠q → max(f(0,2), f(1,1))
   f(0,2) = 1   (f(0,0) m=m → 1)
   f(1,1) n=n → 1 + f(0,0) = 2
  f(1,2) = 2
  f(2,1) = max(f(1,1)=2, f(2,0)=1) = 2
 f(2,2) = 2
 f(3,1) = max(f(2,1)=2, f(3,0)=1) = 2
f(3,2) = 2   ("mn")
```
Repeated states: `f(0,0)`, `f(1,1)`, `f(2,1)`, `f(2,0)` each recur → memoize.

## Boiler Plate Template
Two-sequence prefix DP: match → diagonal + 1, mismatch → best of dropping one side. Bottom-up with a 1-shifted table:
```cpp
int lcs(string str1, string str2) {
    int n = str1.size(), m = str2.size();
    vector<vector<int>> dp(n + 1, vector<int>(m + 1, 0));   // row/col 0 = empty prefix
    for (int i = 1; i <= n; i++) {
        for (int j = 1; j <= m; j++) {
            if (str1[i - 1] == str2[j - 1])
                dp[i][j] = 1 + dp[i - 1][j - 1];             // match: consume both
            else
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1]);  // drop one side
        }
    }
    return dp[n][m];
}
```
Top-down memo form (0-indexed, -1 sentinel):
```cpp
vector<vector<int>> dp(n, vector<int>(m, -1));
function<int(int,int)> f = [&](int i, int j) {
    if (i < 0 || j < 0) return 0;
    if (dp[i][j] != -1) return dp[i][j];
    if (str1[i] == str2[j]) return dp[i][j] = 1 + f(i - 1, j - 1);
    return dp[i][j] = max(f(i - 1, j), f(i, j - 1));
};
return f(n - 1, m - 1);
```
