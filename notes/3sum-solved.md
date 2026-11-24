---

# 3-Sum — Medium
Problem Link: https://leetcode.com/problems/3sum/
Solved Date: 2026-07-25
Pattern Tag: two-pointer / fixed-anchor + opposite-ends
Time Spent: 25 min — wall-clock approx · target 30 min · ✅ under

## SRS Tracking
- Stage: 6
- Review Date: 2027-02-22
- Last Rating: Strong
- Review Count: 3
- Graduated: Yes

---

# Real World Analogy
- You've picked one guest at a party (the anchor). Now you need two *other* guests whose ages,
  added to yours, hit a fixed total. Line everyone up by age (sort); start with the youngest and
  oldest of the remaining crowd and walk them toward each other — too low, bring the young end up;
  too high, bring the old end down.

## Core Insight
Fix one element, and 3-Sum collapses into "two-sum on a sorted array" — which opposite-ends
two-pointers solve in O(n). Sorting is what unlocks both the two-pointer *and* trivial dedup.

## Approach
Sort the array. For each index `i` as the anchor, search the suffix `[i+1 .. n-1]` for a pair
summing to `-nums[i]` using left/right pointers. Skip duplicate anchors and, after each match,
skip duplicate values on both pointers so no triplet is reported twice.

## Mental Model

╔══════════════════════════════════════════╦══════════════════════════════════════════════════════╗
║ Decision                                 ║ Why                                                  ║
╠══════════════════════════════════════════╬══════════════════════════════════════════════════════╣
║ Sort first                               ║ Precondition for opposite-ends two-pointer + dedup   ║
║ Fix anchor i, two-pointer the suffix     ║ Turns O(n³) into O(n²): n anchors × O(n) pair scan   ║
║ sum < target → left++                    ║ Sorted: need a bigger value, only the low end can grow║
║ sum > target → right--                   ║ Sorted: need a smaller value, only the high end shrinks║
║ Skip nums[i]==nums[i-1]                  ║ Same anchor already produced all its triplets        ║
║ After match, skip equal l / equal r      ║ Same pair values would re-emit an identical triplet  ║
╚══════════════════════════════════════════╩══════════════════════════════════════════════════════╝

## Pseudocode
```
sort(nums)
for i in 0..n-1:
    if i > 0 and nums[i] == nums[i-1]: continue        // dedup anchor
    // if nums[i] > 0: break                            // optional prune
    target = -nums[i]
    l = i+1, r = n-1
    while l < r:
        s = nums[l] + nums[r]
        if s == target:
            record (nums[i], nums[l], nums[r])
            l++, r--
            while l < r and nums[l] == nums[l-1]: l++    // dedup left
            while l < r and nums[r] == nums[r+1]: r--    // dedup right
        elif s < target: l++
        else: r--
return ans
```

## Complexity

### Time: O(n²)

╔═══════════════════════╦════════════════╦══════════════════════════════════════════════╗
║ Component             ║ Cost           ║ Why                                          ║
╠═══════════════════════╬════════════════╬══════════════════════════════════════════════╣
║ Sort                  ║ O(n log n)     ║ Standard comparison sort                     ║
║ Anchor × two-pointer  ║ O(n²)          ║ n anchors, each suffix scan is O(n)          ║
║ Total                 ║ O(n²)          ║ Quadratic term dominates n log n             ║
╚═══════════════════════╩════════════════╩══════════════════════════════════════════════╝

### Space: O(1)

╔══════════════════╦══════════╦══════════════════════════════════════════════╗
║ Structure        ║ Size     ║ Why                                          ║
╠══════════════════╬══════════╬══════════════════════════════════════════════╣
║ Pointers l, r    ║ O(1)     ║ Only two indices + target                    ║
║ Sort stack       ║ O(log n) ║ In-place sort recursion (implementation)     ║
║ (Output excluded)║ —        ║ Result array not counted as extra space      ║
╚══════════════════╩══════════╩══════════════════════════════════════════════╝

### Why Optimal
3-Sum has a proven Θ(n²) lower bound in the comparison model; this hits it with O(1) extra space.

╔══════════════════════╦══════════════╦════════════════════════════════════════════╗
║ Algorithm / Approach ║ Time         ║ Note                                       ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ This solution        ║ O(n²)        ║ Sort + fixed anchor + two-pointer          ║
║ Brute force          ║ O(n³)        ║ Three nested loops                         ║
║ Hashset per anchor   ║ O(n²) time   ║ Same time but O(n) space + messier dedup   ║
╚══════════════════════╩══════════════╩════════════════════════════════════════════╝

## Watch Out For
- Anchor dedup guard needs `i > 0` first, else `nums[i-1]` reads out of bounds.
- Dedup the RIGHT pointer too — skipping only left leaks duplicate triplets.
- Skip-while loops must keep the `l < r` bound so pointers can't cross during skipping.
- `target = -nums[i]` — sign flip; a common off-by-sign slip.
- Optional prune: once `nums[i] > 0`, no triplet can reach 0 → `break`.

## Dry Run
Input: `[-1,0,1,2,-1,-4]` → sorted `[-4,-1,-1,0,1,2]`

- i=0 anchor -4, target 4: l/r scan 1→2→3→3 all sum<4, no hit. Move i.
- i=1 anchor -1, target 1:
    - l=2(-1) r=5(2): sum 1 == 1 → record [-1,-1,2]; l++→3, r--→4.
    - l=3(0) r=4(1): sum 1 == 1 → record [-1,0,1]; l++→4, r--→3. Loop ends.
- i=2 anchor -1 == nums[1] → skip (dedup anchor).
- i=3 anchor 0: l=4(1) r=5(2) sum 3 > 0 → r--→4. Loop ends.
Result: [[-1,-1,2], [-1,0,1]] ✓

## Boiler Plate Template
Fixed-anchor + opposite-ends two-pointer with double dedup (C++). Reuse for 3-Sum / 3-Sum Closest /
4-Sum (add one more outer loop) / any "k numbers summing to target on a sorted array".

```cpp
vector<vector<int>> threeSum(vector<int>& nums) {
    vector<vector<int>> ans;
    int n = nums.size();
    sort(nums.begin(), nums.end());
    for (int i = 0; i < n; i++) {
        if (i > 0 && nums[i] == nums[i - 1]) continue;   // dedup anchor
        if (nums[i] > 0) break;                          // prune: all-positive suffix
        int target = -nums[i];
        int l = i + 1, r = n - 1;
        while (l < r) {
            int s = nums[l] + nums[r];
            if (s == target) {
                ans.push_back({nums[i], nums[l], nums[r]});
                l++; r--;
                while (l < r && nums[l] == nums[l - 1]) l++;   // dedup left
                while (l < r && nums[r] == nums[r + 1]) r--;   // dedup right
            } else if (s < target) {
                l++;
            } else {
                r--;
            }
        }
    }
    return ans;
}
```
