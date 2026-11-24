---

# Valid Triangle Number — Medium
Problem Link: https://leetcode.com/problems/valid-triangle-number/
Solved Date: 2026-10-23
Pattern Tag: two-pointer / fix-largest + count-pairs
Time Spent: 60 min — self-reported focus time (wall-clock 112) · target 30 min · ⚠️ over

## SRS Tracking
- Stage: 4
- Review Date: 2026-12-09
- Last Rating: Strong
- Review Count: 3
- Graduated: No

---

# Real World Analogy
- You hold one long stick (the target). Two people walk toward each other along a sorted row of
  shorter sticks, comparing combined reach against yours. Reach too small → the short-end stick is
  useless for everyone remaining, drop it. Reach big enough → the long-end stick works with every
  stick from the short end up to it, so count them all at once and retire it.

## Core Insight
After sorting, only `a + b > c` needs checking (c = largest side). Fix `c` and run opposite-ends
pointers over the prefix: each comparison finishes exactly one element with a certain verdict, so
pointers never reset.

## Approach
Sort. For each `i` from the end (the largest side), set `left = 0`, `right = i-1`. If
`nums[left] + nums[right] > nums[i]`, every `left..right-1` pairs with `right`, so add
`right - left` and move `right` down. Otherwise `left` is too small for every remaining partner,
so move `left` up.

## Mental Model

╔══════════════════════════════════════════╦══════════════════════════════════════════════════════╗
║ Decision                                 ║ Why                                                  ║
╠══════════════════════════════════════════╬══════════════════════════════════════════════════════╣
║ Sort first                               ║ Other two inequalities become implicit; pointers work║
║ Fix the LARGEST side as outer element    ║ Gives a fixed target to compare a+b against          ║
║ Scan prefix [0 .. i-1]                   ║ Only smaller-or-equal values can be the other sides  ║
║ sum > c → cnt += r-l, r--                ║ nums[l..r-1] ≥ nums[l], all pair with r; r is done   ║
║ sum ≤ c → l++                            ║ nums[l] fails with every r' ≤ r; l is done           ║
║ Strict >                                 ║ a+b == c is degenerate (no area); also rejects zeros ║
╚══════════════════════════════════════════╩══════════════════════════════════════════════════════╝

## Pseudocode
```
sort(nums)
cnt = 0
for i = n-1 down to 2:
    l = 0, r = i-1
    while l < r:
        if nums[l] + nums[r] > nums[i]:
            cnt += r - l          // all l..r-1 pair with r
            r--
        else:
            l++
return cnt
```

## Complexity

### Time: O(n²)

╔═══════════════════════╦════════════════╦══════════════════════════════════════════════╗
║ Component             ║ Cost           ║ Why                                          ║
╠═══════════════════════╬════════════════╬══════════════════════════════════════════════╣
║ Sort                  ║ O(n log n)     ║ Comparison sort                              ║
║ Outer loop            ║ n-2 iterations ║ Each index is the largest side once          ║
║ Inner two-pointer     ║ O(i) per i     ║ Every step moves one pointer inward: ≤ i steps║
║ Total                 ║ O(n²)          ║ n × O(n) dominates n log n                   ║
╚═══════════════════════╩════════════════╩══════════════════════════════════════════════╝

### Space: O(1)

╔══════════════════╦══════════╦══════════════════════════════════════════════╗
║ Structure        ║ Size     ║ Why                                          ║
╠══════════════════╬══════════╬══════════════════════════════════════════════╣
║ Pointers, cnt    ║ O(1)     ║ Scalars only                                 ║
║ std::sort stack  ║ O(log n) ║ Introsort recursion — "O(1)" ignores this    ║
║ Input mutation   ║ —        ║ Sorts nums in place                          ║
╚══════════════════╩══════════╩══════════════════════════════════════════════╝

### Why Optimal
Counting triplets by index needs ~n² work in general (output can be Θ(n³), but pair counting
collapses it); no known sub-quadratic solution for the general case.

╔══════════════════════╦══════════════╦════════════════════════════════════════════╗
║ Algorithm / Approach ║ Time         ║ Note                                       ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ This solution        ║ O(n²)        ║ Fix largest + opposite-ends pointers       ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ Sort + binary search ║ O(n² log n)  ║ Fix two smaller sides, bsearch the third   ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ Brute force          ║ O(n³)        ║ Triple loop checking 3 inequalities        ║
╚══════════════════════╩══════════════╩════════════════════════════════════════════╝

## Watch Out For
- **Fix the LARGEST side, not the smallest.** Fixing the smallest (`i` + pointers on the suffix)
  makes both moves "help" on failure, so `right--` discards pairs that a larger `left` would
  validate — undercounts (`[2,2,3,4]` → 2, expected 3). Fixing the target gives one safe move
  per outcome.
- Pointers restart at `0` / `i-1` for each `i`; within one `i` they only move inward — never reset.
- Outer loop ends at `i >= 2` (a triplet needs two indices below `i`).
- Strict `>`: 2+2=4 is degenerate. Zeros fail automatically.
- Count by index: duplicate values count separately.

## Dry Run
`[2, 3, 4, 4]` (sorted), expected 4:
- i=3 (c=4): l=0,r=2: 2+4>4 → cnt+=2, r=1 · 2+3>4 → cnt+=1, r=0 · stop → cnt=3
- i=2 (c=4): l=0,r=1: 2+3>4 → cnt+=1, r=0 · stop → cnt=4
- Fuzz-tested vs O(n³) brute force: 20,000 random arrays, 0 mismatches.

Session notes: first attempt fixed the smallest side with `r` never reset → 2 instead of 3. Diagnosis
(lost triplet because `r` isn't reset) was correct but the proposed fix (reset `r` per `l`) would
make it O(n³). Needed "hint hint hint" to flip to fixing the largest side — same flip as 3-Sum.

## Boiler Plate Template
Count pairs in a sorted prefix whose combination beats a fixed target (triangle / "greater than"
counting). Loop target from the end, pointers on the prefix:

```cpp
sort(nums.begin(), nums.end());
int n = nums.size(), cnt = 0;
for (int i = n - 1; i >= 2; i--) {          // nums[i] = fixed largest / target
    int l = 0, r = i - 1;
    while (l < r) {
        if (nums[l] + nums[r] > nums[i]) {
            cnt += r - l;                    // every l..r-1 pairs with r
            r--;
        } else {
            l++;                             // l too small for all remaining r
        }
    }
}
return cnt;
```
