# Subset Sum Equals Target — Medium
Problem Link: https://takeuforward.org/practice/dsa/subset-sum-equals-to-target (GFG: https://www.geeksforgeeks.org/problems/subset-sum-problem-1611555638/1)
Solved Date: 2026-11-05
Pattern Tag: dp-2d / subset-sum-take-skip-target
Time Spent: 30 min — user-stated · target 30 min · ✅ at limit (wall-clock 107 min, mostly idle)

## SRS Tracking
- Stage: 3
- Review Date: 2026-11-20
- Last Rating: Strong
- Review Count: 1
- Graduated: No

---

# Real World Analogy
Filling a fixed-size box (the target) from a pile of items, each usable once: standing at item i, ask "can the items so far fill exactly this much space?" — either the item goes in (shrinking the remaining space) or it stays out.

## Core Insight
Greedy ("largest that fits") fails, so define `f(i, targ)` = can `arr[0..i]` form sum `targ`, and for each item choose take (`targ - arr[i]`, only if `arr[i] <= targ`) or skip. The state space is only `n × target`, so memoize.

## Approach
Recurse from the last index. `targ == 0` means success (empty subset works); at `i == 0` the only possible subset is `{arr[0]}`. Otherwise OR the take and skip branches. Cache per `(i, targ)`, then roll to bottom-up and keep two rows because row `i` only reads row `i-1`.

## Mental Model

╔══════════════════════════════════════════╦══════════════════════════════════════════════════════╗
║ Decision                                 ║ Why                                                  ║
╠══════════════════════════════════════════╬══════════════════════════════════════════════════════╣
║ Greedy rejected                          ║ [6,4,5,1] t=9: take 6 → 7 ≠ 9, but {4,5} = 9         ║
║ State = (i, remaining targ)              ║ Answer depends only on prefix and what is left       ║
║ Two choices: take / skip                 ║ Each item usable at most once                        ║
║ Take only if arr[i] <= targ              ║ Else remainder goes NEGATIVE (not 0 — 0 means success) ║
║ Check targ == 0 BEFORE i == 0            ║ f(0,0) must return true; arr[0]==0 would say false   ║
║ Existence, not count                     ║ Return bool; take || skip short-circuits             ║
║ Memo tri-state (-1/0/1)                  ║ false must be cached too                             ║
║ Roll rows: prev / curr                   ║ dp[i][*] reads only dp[i-1][*]                       ║
╚══════════════════════════════════════════╩══════════════════════════════════════════════════════╝

## Pseudocode
```
f(i, targ):
  if targ == 0: return true            // check first
  if i == 0: return arr[0] == targ
  if memo[i][targ] cached: return it
  take = (arr[i] <= targ) ? f(i-1, targ - arr[i]) : false
  skip = f(i-1, targ)
  return memo[i][targ] = take || skip
answer = f(n-1, target)

bottom-up (two rows):
  prev[0] = true; if arr[0] <= target: prev[arr[0]] = true
  for i in 1..n-1:
    curr[0] = true
    for j in target..1:
      curr[j] = (arr[i] <= j && prev[j - arr[i]]) || prev[j]
    prev = curr
  return prev[target]
```

## Complexity

### Time: O(n · target)

╔═══════════════════════╦════════════════╦══════════════════════════════════════════════╗
║ Component             ║ Cost           ║ Why                                          ║
╠═══════════════════════╬════════════════╬══════════════════════════════════════════════╣
║ States                ║ O(n · target)  ║ one per (i, tar), each computed once         ║
║ Work per state        ║ O(1)           ║ one compare + two lookups                    ║
║ prev = curr copy      ║ O(target) / row║ adds O(n · target) total, same order         ║
║ Total                 ║ O(n · target)  ║ pseudo-polynomial: linear in target VALUE    ║
╚═══════════════════════╩════════════════╩══════════════════════════════════════════════╝

### Space: O(target) (rolling rows) · O(n · target) (memo / 2D table)

╔══════════════════╦════════════════╦══════════════════════════════════════════════╗
║ Structure        ║ Size           ║ Why                                          ║
╠══════════════════╬════════════════╬══════════════════════════════════════════════╣
║ memo / 2D table  ║ O(n · target)  ║ one cell per state                           ║
║ recursion stack  ║ O(n)           ║ memo version only; absorbed by table term    ║
║ prev + curr      ║ O(target)      ║ two rows replace the table; no stack         ║
╚══════════════════╩════════════════╩══════════════════════════════════════════════╝

### Why Optimal
Subset sum is NP-complete in the input bit-length; O(n · target) is the standard pseudo-polynomial bound, and brute force over subsets is O(2^n).

╔══════════════════════╦══════════════════╦════════════════════════════════════════════╗
║ Algorithm / Approach ║ Time             ║ Note                                       ║
╠══════════════════════╬══════════════════╬════════════════════════════════════════════╣
║ This solution        ║ O(n·target)      ║ O(target) space with rolling rows          ║
╠══════════════════════╬══════════════════╬════════════════════════════════════════════╣
║ Plain recursion      ║ O(2^n)           ║ re-solves (i, tar) pairs                   ║
║ Bitset DP            ║ O(n·target/64)   ║ shift-or: bits |= bits << arr[i]           ║
╚══════════════════════╩══════════════════╩════════════════════════════════════════════╝

## Watch Out For
- `arr[i] > targ` → skip only; the remainder would be negative, not 0.
- Check `targ == 0` before `i == 0`, otherwise `f(0,0)` wrongly returns false.
- Existence question: return bool, don't count ways.
- `arr[0]` read with no guard is UB when `n == 0` (fine if n ≥ 1 is guaranteed).
- Complexity is pseudo-polynomial: depends on the target's value, not its bit length.
- `prev = curr` copies O(target) per row; harmless asymptotically.

## Dry Run
`arr = [6,4,5,1]`, `target = 9`:
```
f(3,9)
├─ take 1 → f(2,8)
│    ├─ take 5 → f(1,3): 4>3 skip only → f(0,3): 6==3 ✘
│    └─ skip   → f(1,8): f(0,4) ✘, f(0,8) ✘           → f(2,8) = false
└─ skip   → f(2,9)
     └─ take 5 → f(1,4) → take 4 → f(0,0): targ==0 ✔  → true
f(3,9) = true     ({4,5})
```
`[1,2,5]`, target 4 → false (no subset reaches 4).

## Boiler Plate Template
0/1 existence over a prefix with a "remaining capacity" dimension — take (if it fits) / skip, memo on (i, remaining):
```cpp
bool isSubsetSum(vector<int> arr, int target) {
    int n = arr.size();
    vector<int> prev(target + 1, 0), curr(target + 1, 0);
    prev[0] = true;                                   // empty subset
    if (arr[0] <= target) prev[arr[0]] = true;        // first item only
    for (int i = 1; i < n; i++) {
        curr[0] = true;
        for (int j = target; j > 0; j--) {
            bool take = (arr[i] <= j) ? prev[j - arr[i]] : false;
            curr[j] = take || prev[j];
        }
        prev = curr;
    }
    return prev[target];
}
// top-down: f(i, tar): tar==0 → true; i==0 → arr[0]==tar; memo[i][tar]; take(if arr[i]<=tar) || skip
// reuses: Partition Equal Subset Sum (target = total/2), Target Sum, Last Stone Weight II
```
