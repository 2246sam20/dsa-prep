
# Split Array Largest Sum — Hard
Problem Link: https://leetcode.com/problems/split-array-largest-sum/ (HelloInterview: https://www.hellointerview.com/learn/code/binary-search/split-array-largest-sum)
Solved Date: 2026-11-02
Pattern Tag: binary-search / search-on-answer-greedy-pack
Time Spent: 19 min — wall-clock approx · target 45 min · ✅ under

## SRS Tracking
- Stage: 4
- Review Date: 2026-12-09
- Last Rating: Strong
- Review Count: 2
- Graduated: No

---

# Real World Analogy
Splitting a conveyor belt of parcels among `k` couriers, each taking one unbroken stretch. You
set a cap on how heavy any courier's stretch may be, then ask "can `k` couriers cover the whole
belt under this cap?" Raise the cap and it only gets easier, so you hunt the *lowest* cap that works.

## Core Insight
Don't search the splits — **binary-search the answer** (the max block sum). "Can we cover everything in ≤ k blocks
with every block ≤ cap?" is monotonic in `cap`, and a greedy left-to-right pack answers it in O(n).

## Approach
The answer lies in `[max(nums), sum(nums)]`: one task alone forces `max`, one worker holding everything gives `sum`.
For a candidate cap, pack tasks greedily into the current block and open a new block only when adding the next
task would exceed the cap. If blocks used ≤ k the cap is feasible, so try lower; otherwise try higher.

## Mental Model

╔══════════════════════════════════════════╦══════════════════════════════════════════════════════╗
║ Decision                                 ║ Why                                                  ║
╠══════════════════════════════════════════╬══════════════════════════════════════════════════════╣
║ lo = max(nums)                           ║ Every task must fit in some block; no cap below it   ║
║ hi = sum(nums)                           ║ One worker takes all — always feasible               ║
║ Feasible → hi = mid - 1                  ║ Looking for the MINIMUM feasible cap; go lower       ║
║ Infeasible → lo = mid + 1                ║ Too tight; every smaller cap is also infeasible      ║
║ Return lo                                ║ After the loop lo = first feasible cap (hi = lo - 1) ║
║ Greedy pack, new block only on overflow  ║ Contiguity + fewest blocks → latest possible cut     ║
║ Check uses cnt <= k, not == k            ║ Fewer blocks can always be split further (n >= k)    ║
╚══════════════════════════════════════════╩══════════════════════════════════════════════════════╝

## Pseudocode
```
lo = max(nums), hi = sum(nums)
while lo <= hi:
    mid = lo + (hi - lo) / 2
    if canSplit(mid):        # blocks needed <= k
        hi = mid - 1         # feasible: try a smaller cap
    else:
        lo = mid + 1         # infeasible: need a bigger cap
return lo

canSplit(cap):
    cnt = 1, cur = 0
    for x in nums:
        cur += x
        if cur > cap:        # x does not fit: start a new block with x
            cur = x
            cnt++
    return cnt <= k
```

## Complexity

### Time: O(n log m), m = sum − max

╔═══════════════════════╦════════════════╦══════════════════════════════════════════════╗
║ Component             ║ Cost           ║ Why                                          ║
╠═══════════════════════╬════════════════╬══════════════════════════════════════════════╣
║ Bounds                ║ O(n)           ║ max_element and accumulate                   ║
║ Binary search steps   ║ O(log m)       ║ Range [max, sum] halves each step            ║
║ Feasibility check     ║ O(n)           ║ One left-to-right greedy pass                ║
║ Total                 ║ O(n log m)     ║ O(log m) checks × O(n) each                  ║
╚═══════════════════════╩════════════════╩══════════════════════════════════════════════╝

### Space: O(1)

╔══════════════════╦══════════╦══════════════════════════════════════════════╗
║ Structure        ║ Size     ║ Why                                          ║
╠══════════════════╬══════════╬══════════════════════════════════════════════╣
║ lo, hi, mid      ║ O(1)     ║ Scalars                                      ║
║ cnt, curr_load   ║ O(1)     ║ Scalars; no recursion, no extra array        ║
╚══════════════════╩══════════╩══════════════════════════════════════════════╝

### Why Optimal
The O(n) check reads every element once and the search needs only log m steps; the DP alternative is strictly slower.

╔══════════════════════╦══════════════╦════════════════════════════════════════════╗
║ Algorithm / Approach ║ Time         ║ Note                                       ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ This solution        ║ O(n log m)   ║ Binary search on answer + greedy check     ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ DP over (i, blocks)  ║ O(k · n²)    ║ dp[j][i] = min over cut points; O(k·n) mem ║
╚══════════════════════╩══════════════╩════════════════════════════════════════════╝

## Watch Out For
- **Direction slip (this solve):** on a *feasible* mid, move `hi = mid - 1`, not `lo = mid + 1`. Searching for the minimum,
  feasible means "go lower". First trace had it backwards, against his own monotonic argument.
- Lower bound is `max(nums)`, not 1 or 0 — a smaller cap cannot place the heaviest task.
- On overflow the new block *starts with* the current task (`cur = x`), not 0 — otherwise the task is dropped.
- Block counter starts at 1 (the first block is open), not 0.
- `hi = sum` can overflow `int` for large inputs; use `long long` if constraints allow.
- Same shape as Capacity To Ship Packages: contiguity makes the predicate a running-sum pack, not a per-item `ceil`.

## Dry Run
`nums = [1,2,3,4,5], k = 2` → `lo = 5, hi = 15`

| lo | hi | mid | check | result | next |
|---|---|---|---|---|---|
| 5 | 15 | 10 | `[1,2,3,4] \| [5]` → 2 | feasible | hi = 9 |
| 5 | 9 | 7 | `[1,2,3] \| [4] \| [5]` → 3 | infeasible | lo = 8 |
| 8 | 9 | 8 | `[1,2,3] \| [4] \| [5]` → 3 | infeasible | lo = 9 |
| 9 | 9 | 9 | `[1,2,3] \| [4,5]` → 2 | feasible | hi = 8 |

Loop ends `lo = 9 > hi = 8` → return `lo = 9` (`[1,2,3] | [4,5]`, max 9).

## Boiler Plate Template
Minimize-the-maximum with contiguous blocks (search on answer, greedy-pack predicate):

```cpp
class Solution {
public:
    // Can nums be packed into <= k contiguous blocks, each with sum <= cap?
    bool check(int cap, int k, vector<int>& nums) {
        int cnt = 1, cur = 0;
        for (int x : nums) {
            cur += x;
            if (cur > cap) {      // x overflows: it opens a new block
                cur = x;
                cnt++;
            }
        }
        return cnt <= k;
    }

    int splitArray(vector<int>& nums, int k) {
        int lo = *max_element(nums.begin(), nums.end());   // heaviest single task
        int hi = accumulate(nums.begin(), nums.end(), 0);  // one worker takes all
        while (lo <= hi) {
            int mid = lo + (hi - lo) / 2;
            if (check(mid, k, nums)) hi = mid - 1;  // feasible: look lower
            else                     lo = mid + 1;  // infeasible: look higher
        }
        return lo;                                  // first feasible cap
    }
};
```
