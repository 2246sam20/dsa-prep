---

# Search in Rotated Sorted Array — Medium
Problem Link: https://leetcode.com/problems/search-in-rotated-sorted-array/  (HelloInterview: https://www.hellointerview.com/learn/code/binary-search/search-in-rotated-sorted-array)
Solved Date: 2026-10-23
Pattern Tag: binary-search / rotated-array
Time Spent: 17 min — wall-clock approx · target 30 min · ✅ under

## SRS Tracking
- Stage: 4
- Review Date: 2026-11-28
- Last Rating: Strong
- Review Count: 2
- Graduated: No

---

# Real World Analogy
- A sorted phone book that was cut at one page and the two parts swapped. Open to any page: on one side of your thumb the names are still in A→Z order, so you can tell instantly whether your name falls inside that side. If not, it must be on the other side.

## Recognition
- Recognition cue: "rotated sorted array" + search for a target in O(log n) — sorted in two pieces, not one.
- Confusable with: plain binary search (not named in the 2026-11-13 review) — a single `nums[mid]` vs `target` comparison can't pick a side because the array is only piecewise sorted; one half is always sorted, so test the target against that half.

## Core Insight
Whatever `mid` you pick, at least one of `[lo..mid]` / `[mid..hi]` is fully sorted — range-check the target against that sorted half to decide which half to discard.

## Approach
Binary search as usual. At each `mid`, find which half is sorted by comparing `nums[lo]` with `nums[mid]`. If the target lies within the sorted half's endpoints, search there; otherwise search the other half. Halves the space every step.

## Mental Model

╔══════════════════════════════════════════╦══════════════════════════════════════════════════════╗
║ Decision                                 ║ Why                                                  ║
╠══════════════════════════════════════════╬══════════════════════════════════════════════════════╣
║ nums[mid] == target → return             ║ Check first; lets range checks skip mid itself       ║
║ nums[lo] <= nums[mid] → left sorted      ║ Rotation drop-off is not inside [lo..mid]            ║
║ `<=` not `<` in the sorted-half test     ║ lo == mid (2-element window): left half = 1 element  ║
║ Target in sorted half's range → go there ║ Only a sorted half lets us trust endpoint comparison ║
║ Else → discard sorted half               ║ Target can only be in the unsorted half (or absent)  ║
╚══════════════════════════════════════════╩══════════════════════════════════════════════════════╝

## Pseudocode
```
lo = 0, hi = n-1
while lo <= hi
  mid = lo + (hi-lo)/2
  if nums[mid] == target: return mid
  if nums[lo] <= nums[mid]            // left half sorted
    if nums[lo] <= target < nums[mid]: hi = mid-1
    else:                              lo = mid+1
  else                                 // right half sorted
    if nums[mid] < target <= nums[hi]: lo = mid+1
    else:                              hi = mid-1
return -1
```

## Complexity

### Time: O(log n)

╔═══════════════════════╦════════════════╦══════════════════════════════════════════════╗
║ Component             ║ Cost           ║ Why                                          ║
╠═══════════════════════╬════════════════╬══════════════════════════════════════════════╣
║ Loop iterations       ║ O(log n)       ║ Each step discards half the search space     ║
║ Work per iteration    ║ O(1)           ║ A few comparisons                            ║
║ Total                 ║ O(log n)       ║ n → n/2 → … → 1                              ║
╚═══════════════════════╩════════════════╩══════════════════════════════════════════════╝

### Space: O(1)

╔══════════════════╦══════════╦══════════════════════════════════════════════╗
║ Structure        ║ Size     ║ Why                                          ║
╠══════════════════╬══════════╬══════════════════════════════════════════════╣
║ lo, hi, mid      ║ O(1)     ║ Three ints, iterative — no recursion stack   ║
╚══════════════════╩══════════╩══════════════════════════════════════════════╝

### Why Optimal
Lookup in a (rotated) sorted array can't beat O(log n) without scanning; halving the range is the best a comparison search can do.

╔══════════════════════╦══════════════╦════════════════════════════════════════════╗
║ Algorithm / Approach ║ Time         ║ Note                                       ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ This solution        ║ O(log n)     ║ One pass, sorted-half check                ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ Find pivot + 2 BS    ║ O(log n)     ║ Same bound, more code, two searches        ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ Linear scan          ║ O(n)         ║ Ignores sortedness — fails the O(log n) ask║
╚══════════════════════╩══════════════╩════════════════════════════════════════════╝

## Watch Out For
- `nums[lo] <= nums[mid]` needs `<=` — with `<`, a 2-element window (lo == mid) picks the wrong half.
- Check `nums[mid] == target` BEFORE the range checks; then ranges can be strict on the `mid` side (your code used `>=`/`<=` — harmless but redundant).
- Verbal slip to avoid: say the `mid == target` check and WHY `<=` out loud when describing the approach.
- Unrotated array (rotation 0), single element, and target absent all fall out of the same loop — no special cases.
- Assumes NO duplicates; with duplicates `nums[lo] == nums[mid]` is ambiguous (Search in Rotated Sorted Array II).

## Dry Run
`nums = [5,1,2,3,4], target = 1`
- lo=0, hi=4, mid=2 (2). 5<=2? No → right sorted [2,3,4]. 2<1<=4? No → hi=1
- lo=0, hi=1, mid=0 (5). 5<=5 → left sorted [5]. 5<=1<5? No → lo=1
- lo=1, hi=1, mid=1 (1) == target → return 1 ✅

## Boiler Plate Template
Rotated-array search (distinct values). Matches `cheatsheet-group5-binary-search.md § ROTATED SORTED ARRAY`.

```cpp
int search(vector<int>& nums, int target) {
    int lo = 0, hi = (int)nums.size() - 1;
    while (lo <= hi) {
        int mid = lo + (hi - lo) / 2;
        if (nums[mid] == target) return mid;

        if (nums[lo] <= nums[mid]) {                          // LEFT half sorted
            if (nums[lo] <= target && target < nums[mid]) hi = mid - 1;
            else lo = mid + 1;
        } else {                                              // RIGHT half sorted
            if (nums[mid] < target && target <= nums[hi]) lo = mid + 1;
            else hi = mid - 1;
        }
    }
    return -1;
}
```
