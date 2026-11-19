# Subsets — Medium
Problem Link: https://leetcode.com/problems/subsets/ (HelloInterview: https://www.hellointerview.com/learn/code/backtracking/subsets)
Solved Date: 2026-10-18
Pattern Tag: backtracking / subsets-take-skip
Time Spent: 20 min — self-reported (wall-clock 49) · target 30 min · ✅ under

## SRS Tracking
- Stage: 4
- Review Date: 2026-11-28
- Last Rating: Strong
- Review Count: 3
- Graduated: No

---

# Real World Analogy
Packing for a trip with n items on the bed: for each item you decide "in the bag" or "stays home". Every complete set of decisions is one possible packing list, and there are 2ⁿ of them.

## Recognition
- Recognition cue: "find all subsets" — the statement asks to LIST every subset (the power set), not count or optimize; n ≤ 10 fits the 2ⁿ budget.
- Confusable with: DP (not named in the 2026-11-13 review) — DP counts or optimizes over overlapping subproblems; here every subset must be output, so there is nothing to cache.

## Core Insight
Every subset is one sequence of n independent take/skip decisions, so the recursion tree has 2ⁿ leaves and each leaf IS one subset. Record `path` only at the leaf.

## Approach
Recurse over the index. At each index, push `nums[ind]` (take), recurse, pop (undo), then recurse again without it (skip). When `ind == n`, copy `path` into the answer.

## Mental Model

╔══════════════════════════════════════════╦══════════════════════════════════════════════════════╗
║ Decision                                 ║ Why                                                  ║
╠══════════════════════════════════════════╬══════════════════════════════════════════════════════╣
║ Two branches per index: take / skip      ║ Each element is independently in or out              ║
║ Record ONLY at `ind == n`                ║ Recording at every call duplicates subsets           ║
║ push → recurse → pop → recurse           ║ pop restores `path` so the skip branch starts clean  ║
║ `path` shared by reference               ║ One vector reused; copy only when saving             ║
║ `ans.push_back(path)` copies             ║ By-value push_back copies; later mutation is safe    ║
║ No dedup logic needed                    ║ Elements are unique, so leaves are unique            ║
╚══════════════════════════════════════════╩══════════════════════════════════════════════════════╝

## Pseudocode
```
backtrack(ind):
  if ind == n:
    ans.add(copy of path)
    return
  path.push(nums[ind])      // take
  backtrack(ind + 1)
  path.pop()                // undo
  backtrack(ind + 1)        // skip
```

## Complexity

### Time: O(n · 2ⁿ)

╔═══════════════════════╦════════════════╦══════════════════════════════════════════════╗
║ Component             ║ Cost           ║ Why                                          ║
╠═══════════════════════╬════════════════╬══════════════════════════════════════════════╣
║ Recursion calls       ║ O(2ⁿ)          ║ Binary tree of depth n → 2ⁿ⁺¹ − 1 calls      ║
║ push/pop per call     ║ O(1)           ║ vector back operations                       ║
║ Copy at each leaf     ║ O(n) × 2ⁿ      ║ Avg subset length is n/2 → Θ(n) per copy     ║
║ Total                 ║ O(n · 2ⁿ)      ║ Copy cost dominates                          ║
╚═══════════════════════╩════════════════╩══════════════════════════════════════════════╝

### Space: O(n) auxiliary, O(n · 2ⁿ) including output

╔══════════════════╦════════════╦══════════════════════════════════════════════╗
║ Structure        ║ Size       ║ Why                                          ║
╠══════════════════╬════════════╬══════════════════════════════════════════════╣
║ Recursion stack  ║ O(n)       ║ Depth n + 1                                  ║
║ `path`           ║ O(n)       ║ At most n elements                           ║
║ `ans` (output)   ║ O(n · 2ⁿ)  ║ 2ⁿ subsets × avg n/2; EXCLUDED by convention ║
╚══════════════════╩════════════╩══════════════════════════════════════════════╝

### Why Optimal
The output itself has 2ⁿ subsets of average length n/2, so any algorithm must write Θ(n · 2ⁿ) elements.

╔══════════════════════╦══════════════╦════════════════════════════════════════════╗
║ Algorithm / Approach ║ Time         ║ Note                                       ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ This solution        ║ O(n · 2ⁿ)    ║ Take/skip backtracking, matches the output ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ Bitmask 0..2ⁿ−1      ║ O(n · 2ⁿ)    ║ Same bound, iterative                      ║
╚══════════════════════╩══════════════╩════════════════════════════════════════════╝

## Watch Out For
- Record ONLY at the leaf (`ind == n`). Recording at every call as well produces duplicates ([] ×3, [1] ×2 for `[1,2]`: 7 entries instead of 4). This was the first-draft mistake.
- State `k` precisely: avg subset length is n/2, so the bound is O(n · 2ⁿ), not "O(2ⁿ · k)".
- Pop before the skip branch; a missed pop leaks the taken element into every later subset.
- Empty subset and full array both count. Result has 2ⁿ entries.
- Separate auxiliary O(n) from output O(n · 2ⁿ) when stating space.
- Duplicates in `nums` (Subsets II) need sort + skip-same-at-same-level; this unique-element version does not.

## Dry Run
`nums = [1,2]`
```
f(0,[])
├ take 1: f(1,[1])
│   ├ take 2: f(2,[1,2])  leaf → ans += [1,2]
│   └ skip 2: f(2,[1])    leaf → ans += [1]
└ skip 1: f(1,[])
    ├ take 2: f(2,[2])    leaf → ans += [2]
    └ skip 2: f(2,[])     leaf → ans += []
```
Result: `[[1,2],[1],[2],[]]`, 4 = 2² subsets.

## Boiler Plate Template
Use for: generate every subset / every include-exclude combination of a unique-element array.

```cpp
void backtrack(int ind, vector<int>& nums, vector<int>& path,
               vector<vector<int>>& ans) {
    if (ind == (int)nums.size()) {
        ans.push_back(path);               // copy at the leaf only
        return;
    }
    path.push_back(nums[ind]);             // take
    backtrack(ind + 1, nums, path, ans);
    path.pop_back();                       // undo
    backtrack(ind + 1, nums, path, ans);   // skip
}
```
