# Group 7 — Dynamic Programming
# Patterns: 1D last-piece count (memoized) · 1D suffix-partition existence (dict) · 2D grid-paths count · 2D take/skip (i, prev) · 2D two-string prefix match (LCS) · more variants added as solved
# Prerequisite: Group 3 (Tree DFS) for recursion shape, Group 6 (Backtracking) for "all ways" thinking
# Daily read: open this when a problem says "number of ways" and the choices overlap (3 min)
# Boilerplate below is C++ and mirrors the solved cards exactly (card = source of truth).

---

## ── 1D DP (count ways by LAST PIECE — decode ways) ─────────────────────────
# Real world: climbing stairs where each step type has its own entry rule — count routes by what the final step was.
# Use when: count partitions/decodings of a sequence where the last piece has a few allowed shapes, each with a validity gate.
# Card: decode-ways-solved.md

```cpp
int f(int i, const string& s, vector<int>& memo) {
    if (i < 0) return 1;                       // empty prefix
    if (i == 0) return s[0] != '0';
    if (memo[i] != -1) return memo[i];
    int one = 0, two = 0;
    if (s[i] != '0') one = f(i - 1, s, memo);  // last piece: 1 char
    int num = (s[i - 1] - '0') * 10 + (s[i] - '0');
    if (num >= 10 && num <= 26) two = f(i - 2, s, memo);  // last piece: 2 chars
    return memo[i] = one + two;
}
// bottom-up O(1) space: prev2 = 1, prev1 = (s[0] != '0'); roll forward with same two gates
```

⚠️ Watch out:
- Gate EACH term separately: '0' kills take_one, "0x" / 27+ kills take_two.
- `f(-1) = 1` (empty prefix) so a valid 2-digit piece at i=1 works; a fixed constant for `f(1)` is wrong.
- Compare to the char `'0'`, not int 0. Leading zero → whole answer 0.
- Memoize on index (two parents reach each state); count the recursion stack in space (O(n)).
- Complexity: time O(n); space O(n) memo + stack, O(1) bottom-up.

---

## ── 2D DP (count grid paths — unique paths) ────────────────────────────────
# Real world: walking a city grid east/south only — each intersection is entered from the north or west street, so its routes = sum of those two.
# Use when: count monotone paths in a grid (right/down), or any cell whose value is built from fixed predecessors above/left.
# Card: unique-paths-solved.md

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

⚠️ Watch out:
- Base cases are row 0 AND column 0 (hand dry runs: don't write `dp[0][1]` twice and drop `dp[1][0]`).
- `m = 1` or `n = 1` → 1; the fill loop never runs.
- 1D form: init the whole row to 1, start both loops at 1; old `dp[j]` is the cell above.
- Name it right: optimal substructure + overlapping subproblems (counting, not optimizing).
- Closed form C(m+n-2, m-1) is O(min(m,n)), but only the DP survives obstacles/extra constraints. Use `long long`, multiply then divide stepwise.
- Complexity: time O(m·n); space O(m·n), O(n) rolling row.

---

## ── 2D DP (take/skip over index + last-taken index — LIS) ───────────────────
# Real world: stepping stones where you may only step onto a taller stone than the one you stand on — walk past or step on; the future depends only on the last stone you took.
# Use when: longest/best SUBSEQUENCE with an ordering gate between consecutive picks, and greedy can't decide locally.
# Card: longest-increasing-subsequence-solved.md

```cpp
// top-down: f(i, prev) = best from index i on, last taken at prev (-1 = none)
int f(int i, int prev, vector<int>& a, vector<vector<int>>& memo) {
    if (i == (int)a.size()) return 0;
    int& r = memo[i][prev + 1];                    // prev = -1 → slot 0
    if (r != -1) return r;
    int take = 0;
    if (prev == -1 || a[i] > a[prev]) take = 1 + f(i + 1, i, a, memo);
    return r = max(take, f(i + 1, prev, a, memo));
}
// call: memo(n, vector<int>(n + 1, -1)); f(0, -1, a, memo)

// bottom-up: prev shifted by +1 (0 = none)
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

⚠️ Watch out:
- Strict `>`: equal values must not chain (`[7,7,7]` → 1).
- Bottom-up: shift `prev` by +1; take goes to `dp[i+1][i+1]`, loop `prev` only up to `i`.
- Memoize on the prev INDEX, never the value. Answer is `dp[0][0]`.
- Complexity: time O(n²); space O(n²), O(n) with a rolling row. Simpler alt: `dp[i]` = LIS ending at i. Optimal: O(n log n) tails.

---

## ── 1D DP (suffix partition EXISTENCE with dictionary — word break) ────────
# Real world: laying tiles end-to-end along a strip — standing at square i, try every tile that fits here and keep it only if the rest of the strip is tileable.
# Use when: "can this sequence be split into pieces from a set?" — first piece has variable length, each candidate gated by a set lookup; answer is a bool.
# Card: word-break-solved.md

```cpp
bool check(int ind, const string& s, unordered_set<string>& dict, vector<int>& dp) {
    if (ind == (int)s.size()) return true;          // empty suffix
    if (dp[ind] != -1) return dp[ind];
    bool ret = false;
    for (int j = ind; j < (int)s.size(); j++) {
        string word = s.substr(ind, j - ind + 1);
        if (dict.count(word)) ret = check(j + 1, s, dict, dp);
        if (ret) break;                             // existence → short-circuit
    }
    return dp[ind] = ret;
}
// wrapper: unordered_set<string> dict(wordDict.begin(), wordDict.end());
//          vector<int> dp(s.size(), -1); return check(0, s, dict, dp);

// bottom-up (no stack): dp[0] = true; for i in 1..n: for j in 0..i-1:
//   if (dp[j] && dict.count(s.substr(j, i - j))) { dp[i] = true; break; }  → dp[n]
```

⚠️ Watch out:
- Base `f(n) = true` (empty suffix); cache `false` too (tri-state -1/0/1) or failures re-explore.
- `substr` + hash cost O(length), so time is O(n³) — not O(n²); cap `j` at the longest word → O(n·L²).
- Existence ⇒ OR with `break`; counting would sum instead (contrast with decode ways).
- Words are reusable; space is O(n) for memo + stack (bottom-up removes the stack only); dict is input-sized, O(Σ|w|).

---

## ── 2D DP (0/1 take/skip + remaining-target — subset sum) ──────────────────
# Real world: filling a fixed-size box from a pile of items, each usable once — at item i, ask "can the items so far fill exactly this much space?" Item goes in (space shrinks) or stays out.
# Use when: "does a subset hit EXACTLY this target/capacity?" — each element used at most once, answer is a bool, greedy fails ([6,4,5,1] t=9).
# Card: subset-sum-equals-target-solved.md

```cpp
// top-down: f(i, tar) = can arr[0..i] form sum tar
bool f(int i, int tar, vector<int>& a, vector<vector<int>>& memo) {
    if (tar == 0) return true;                     // check BEFORE i==0
    if (i == 0) return a[0] == tar;
    int& r = memo[i][tar];
    if (r != -1) return r;
    bool take = (a[i] <= tar) ? f(i - 1, tar - a[i], a, memo) : false;
    return r = take || f(i - 1, tar, a, memo);
}
// call: memo(n, vector<int>(target + 1, -1)); f(n - 1, target, a, memo)

// bottom-up, two rolling rows: O(target) space
vector<int> prev(target + 1, 0), curr(target + 1, 0);
prev[0] = true;
if (a[0] <= target) prev[a[0]] = true;
for (int i = 1; i < n; i++) {
    curr[0] = true;
    for (int j = target; j > 0; j--)
        curr[j] = ((a[i] <= j) ? prev[j - a[i]] : false) || prev[j];
    prev = curr;
}
return prev[target];
```

⚠️ Watch out:
- `a[i] > tar` → skip only; remainder would go NEGATIVE, not 0 (0 = success).
- Check `tar == 0` before `i == 0`, else `f(0,0)` wrongly returns false.
- Existence ⇒ bool OR; counting ways would sum instead.
- Complexity: time O(n·target) (pseudo-polynomial); space O(n·target) memo, O(target) rolling rows. `a[0]` read needs n ≥ 1.
- Same skeleton: Partition Equal Subset Sum (target = total/2), Target Sum, Last Stone Weight II.

---

## ── 2D DP (two-string prefix match / drop-one-side — LCS) ──────────────────
# Real world: comparing two playlists for songs in common, in the same order — if the last songs match they pair up and you step back on both; if not, one of them is unused, so drop the last song of either list and keep the better result.
# Use when: two sequences, and the answer is "longest/best alignment or common part" built from prefixes of BOTH (LCS, Edit Distance, Longest Palindromic Subsequence via s vs reverse(s)).
# Card: longest-common-subsequence-solved.md

```cpp
// bottom-up, 1-shifted table: dp[i][j] = LCS of str1[0..i-1], str2[0..j-1]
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

// top-down memo (0-indexed, -1 sentinel)
vector<vector<int>> dp(n, vector<int>(m, -1));
function<int(int,int)> f = [&](int i, int j) {
    if (i < 0 || j < 0) return 0;
    if (dp[i][j] != -1) return dp[i][j];
    if (str1[i] == str2[j]) return dp[i][j] = 1 + f(i - 1, j - 1);
    return dp[i][j] = max(f(i - 1, j), f(i, j - 1));
};
return f(n - 1, m - 1);
```

⚠️ Watch out:
- Memo sentinel is -1, not 0: LCS = 0 is a valid answer.
- 1-shifted table reads `str[i-1]` / `str[j-1]` — the classic off-by-one.
- Match → diagonal only; don't also branch on the other two.
- Subsequence ≠ substring: a mismatch does NOT reset to 0.
- Complexity: time O(n·m); space O(n·m), O(min(n,m)) with two rolling rows (read `prev[j-1]` before overwriting). Memo stack depth O(n+m).
- Returns the LENGTH; to recover the string, walk back from `dp[n][m]`.

---

## Solved Card Examples
- 1D last-piece count (decode ways): `decode-ways-solved.md`
- 2D 0/1 take/skip + remaining-target existence (subset sum): `subset-sum-equals-target-solved.md`
- 1D suffix-partition existence with dict (word break): `word-break-solved.md`
- 2D grid-paths count (unique paths): `unique-paths-solved.md`
- 2D take/skip over (i, prev) (LIS): `longest-increasing-subsequence-solved.md`
- 2D two-string prefix match / drop-one-side (LCS): `longest-common-subsequence-solved.md`
