# Count Subsets with Sum K — Medium
Problem Link: https://takeuforward.org/practice/dsa/count-subsets-with-sum-k
Solved Date: 2026-11-11
Pattern Tag: dp-2d / count-subsets-take-skip-target
Time Spent: 36 min — wall-clock approx · target 30 min · ⚠️ over

## SRS Tracking
- Stage: 3
- Review Date: 2026-11-29
- Last Rating: Strong
- Review Count: 1
- Graduated: No

---

# Real World Analogy
Counting the different ways to fill a fixed-size box from a pile of items, each usable once: standing at item i with `tar` space left, every way either puts the item in (space shrinks) or leaves it out — add the two tallies.

## Core Insight
Same take/skip skeleton as Subset Sum (existence), but the question flips to "how many ways", so the two branches are ADDED (mod 10⁹+7) instead of OR-ed. `f(i, tar)` = ways `arr[0..i]` can form `tar`; subproblems overlap, so memoize on `(i, tar)`.

## Approach
Recurse from the last index. `tar == 0` contributes 1 way (the empty choice from the remaining prefix); at `i == 0` the only subset is `{arr[0]}`. Otherwise `take` (only if `arr[i] <= tar`) + `notTake`, cached per state. Roll bottom-up, and since row `i` reads only row `i-1`, two 1D rows suffice.

## Mental Model

╔══════════════════════════════════════════╦══════════════════════════════════════════════════════╗
║ Decision                                 ║ Why                                                  ║
╠══════════════════════════════════════════╬══════════════════════════════════════════════════════╣
║ Count by INDEX choices, not values       ║ [2,2,2,2] K=4 → 6 subsets (C(4,2)), not 1            ║
║ State = (i, remaining tar)               ║ Answer depends only on prefix and what is left       ║
║ Two choices: take / notTake              ║ Each element used at most once                       ║
║ Take only if arr[i] <= tar               ║ Else remainder goes negative (invalid, not 0)        ║
║ Check tar == 0 BEFORE i == 0             ║ f(i, 0) = 1 for any i; f(0,0) must not hit arr[0]==0 ║
║ Combine with + not ||                    ║ Counting ways, not existence                         ║
║ Mod every addition                       ║ Counts grow ~2^n; each term < MOD so sum fits int    ║
║ Memo init -1 (0 is a valid count)        ║ "0 ways" is a real cached answer                     ║
║ Roll rows: prev / curr                   ║ dp[i][*] reads only dp[i-1][*]                       ║
╚══════════════════════════════════════════╩══════════════════════════════════════════════════════╝

## Pseudocode
```
f(i, tar):
  if tar == 0: return 1
  if i == 0:   return arr[0] == tar ? 1 : 0
  if memo[i][tar] != -1: return memo[i][tar]
  take    = (arr[i] <= tar) ? f(i-1, tar - arr[i]) : 0
  notTake = f(i-1, tar)
  return memo[i][tar] = (take + notTake) % MOD
answer = f(n-1, K)

bottom-up (2D → two rows):
  dp[i][0] = 1 for all i
  if arr[0] <= K: dp[0][arr[0]] = 1
  for i in 1..n-1:
    for tar in 1..K:
      take    = (arr[i] <= tar) ? dp[i-1][tar - arr[i]] : 0
      dp[i][tar] = (take + dp[i-1][tar]) % MOD
  return dp[n-1][K]
```

## Complexity

### Time: O(n · K)

╔═══════════════════════╦════════════════╦══════════════════════════════════════════════╗
║ Component             ║ Cost           ║ Why                                          ║
╠═══════════════════════╬════════════════╬══════════════════════════════════════════════╣
║ States                ║ O(n · K)       ║ one per (i, tar), each computed once         ║
║ Work per state        ║ O(1)           ║ one compare, two lookups, one add + mod      ║
║ Total                 ║ O(n · K)       ║ pseudo-polynomial: linear in K's VALUE       ║
╚═══════════════════════╩════════════════╩══════════════════════════════════════════════╝

### Space: O(K) with two rows · O(n · K) memo / 2D table

╔══════════════════╦════════════════╦══════════════════════════════════════════════╗
║ Structure        ║ Size           ║ Why                                          ║
╠══════════════════╬════════════════╬══════════════════════════════════════════════╣
║ memo / 2D table  ║ O(n · K)       ║ one cell per state                           ║
║ recursion stack  ║ O(n)           ║ memo version only; i drops 1 per call        ║
║ prev + curr      ║ O(K)           ║ row i reads only row i-1; no stack           ║
╚══════════════════╩════════════════╩══════════════════════════════════════════════╝

### Why Optimal
Counting subsets with a given sum is #P-style hard in the bit-length of K; O(n · K) is the standard pseudo-polynomial bound, vs O(2^n) enumeration.

╔══════════════════════╦══════════════════╦════════════════════════════════════════════╗
║ Algorithm / Approach ║ Time             ║ Note                                       ║
╠══════════════════════╬══════════════════╬════════════════════════════════════════════╣
║ This solution        ║ O(n·K)           ║ O(K) space with rolling rows               ║
╠══════════════════════╬══════════════════╬════════════════════════════════════════════╣
║ Plain recursion      ║ O(2^n)           ║ re-solves the same (i, tar) pairs          ║
╚══════════════════════╩══════════════════╩════════════════════════════════════════════╝

## Watch Out For
- Subsets are counted by index choice, so duplicate values count separately.
- `arr[i] > tar` → notTake only; never recurse into a negative target.
- Check `tar == 0` before `i == 0`. Valid here only because `arr[i] >= 1`; with zeros allowed, `f(0,0)` must return 2 when `arr[0] == 0` (this base case breaks).
- Memo sentinel must be -1, not 0 (0 ways is a real answer).
- `(take + notTake) % MOD`: each term < MOD, so the sum stays under INT_MAX; use long long if MOD changes.
- Complexity is pseudo-polynomial in K's value.

## Dry Run
`arr = [1,2,3]`, `K = 3` (answer 2: `{3}`, `{1,2}`):
```
f(2,3)
├─ take 3 → f(1,0) = 1                       ({3})
└─ skip   → f(1,3)
     ├─ take 2 → f(0,1): arr[0]==1 → 1      ({1,2})
     └─ skip   → f(0,3): 1 != 3 → 0
     f(1,3) = 1
f(2,3) = 1 + 1 = 2

table (cols tar 0..3):
 i=0 (1): [1,1,0,0]
 i=1 (2): [1,1,1,1]
 i=2 (3): [1,1,1,2]  → answer dp[2][3] = 2
```
`[2,2,2,2]`, K=4 → 6.

## Boiler Plate Template
0/1 counting over a prefix with a "remaining capacity" dimension — take (if it fits) + notTake, rolled to two rows:
```cpp
int perfectSum(vector<int>& arr, int K) {
    const int MOD = 1e9 + 7;
    int n = arr.size();
    vector<int> prev(K + 1, 0), curr(K + 1, 0);
    prev[0] = 1;                                      // empty choice
    if (arr[0] <= K) prev[arr[0]] = 1;                // first item only (arr[i] >= 1)
    for (int i = 1; i < n; i++) {
        curr[0] = 1;
        for (int tar = 1; tar <= K; tar++) {
            int take = (arr[i] <= tar) ? prev[tar - arr[i]] : 0;
            curr[tar] = (take + prev[tar]) % MOD;
        }
        prev = curr;
    }
    return prev[K];
}
// top-down: f(i,tar): tar==0 → 1; i==0 → arr[0]==tar; memo[i][tar]; take(if arr[i]<=tar) + notTake
// reuses: Target Sum, Partition Equal Subset Sum (count form), Coin Change II (unbounded variant)
```
