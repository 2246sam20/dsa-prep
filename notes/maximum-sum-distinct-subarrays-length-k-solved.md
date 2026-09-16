---

# Maximum Sum of Distinct Subarrays With Length K — Medium
Problem Link: https://leetcode.com/problems/maximum-sum-of-distinct-subarrays-with-length-k/
Solved Date: 2026-08-02
Pattern Tag: sliding-window
Time Spent: 37 min — wall-clock approx · target 30 min · ⚠️ over

## SRS Tracking
- Stage: 3
- Review Date: 2026-08-22
- Last Rating: Strong
- Review Count: 1
- Graduated: No

---

# Real World Analogy
- A ticket scanner watching a rolling k-person queue window: it only cares about the sum of
  the group AND whether anyone in that group is a repeat face. A frequency counter tells you
  instantly whether the group is "clean" (all unique) without re-scanning everyone each time.

## Core Insight
Fixed window of size k + a frequency map. The window is valid exactly when the map's key count
equals k (no duplicates). Track sum incrementally; only compare-to-max when valid.

## Approach
Slide right, add element to sum and increment its count in the map. Once window hits size k,
check `map.size() == k` (valid → compare to max), then remove the leftmost element (subtract
from sum, decrement its count, erase key if count hits 0) and advance left.

## Mental Model

╔══════════════════════════════════════════╦══════════════════════════════════════════════════════╗
║ Decision                                 ║ Why                                                  ║
╠══════════════════════════════════════════╬══════════════════════════════════════════════════════╣
║ Frequency map, not a plain set            ║ Duplicates within window need counts, not just       ║
║                                           ║ presence — a plain set.erase() on removal is wrong   ║
║                                           ║ when the value still occurs elsewhere in the window  ║
║ Validity = map.size() == k                ║ map holds only currently-present distinct keys; size ║
║                                           ║ equals window size only when zero duplicates exist   ║
║ Erase key only when count hits 0          ║ Removing one occurrence must not drop a key that      ║
║                                           ║ still has other occurrences in the window            ║
╚══════════════════════════════════════════╩══════════════════════════════════════════════════════╝

## Pseudocode
```
curr = 0, start = 0, maxans = -infinity
freq = {}
for end in 0..n-1:
    curr += nums[end]
    freq[nums[end]]++
    if end - start + 1 == k:
        if freq.size() == k:
            maxans = max(maxans, curr)
        curr -= nums[start]
        freq[nums[start]]--
        if freq[nums[start]] == 0: erase key
        start++
return maxans == -infinity ? 0 : maxans
```

## Complexity

### Time: O(n)

╔═══════════════════════╦════════════════╦══════════════════════════════════════════════╗
║ Component             ║ Cost           ║ Why                                          ║
╠═══════════════════════╬════════════════╬══════════════════════════════════════════════╣
║ Single pass, n elems   ║ O(n)           ║ Each element added to map/sum once, removed  ║
║                       ║                ║ once — O(1) amortized per hashmap op          ║
║ Total                 ║ O(n)           ║                                               ║
╚═══════════════════════╩════════════════╩══════════════════════════════════════════════╝

### Space: O(k)

╔══════════════════╦══════════╦══════════════════════════════════════════════╗
║ Structure        ║ Size     ║ Why                                          ║
╠══════════════════╬══════════╬══════════════════════════════════════════════╣
║ freq map          ║ O(k)     ║ Holds at most k distinct keys — one window's worth ║
╚══════════════════╩══════════╩══════════════════════════════════════════════╝

### Why Optimal
Every element must be examined at least once to know its value, so O(n) is the floor — can't
do better than a single pass.

╔══════════════════════╦══════════════╦════════════════════════════════════════════╗
║ Algorithm / Approach ║ Time         ║ Note                                       ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ This solution        ║ O(n)         ║ Fixed window, frequency map validity check  ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ Brute force           ║ O(n·k²)      ║ Recheck distinctness pairwise per window    ║
╚══════════════════════╩══════════════╩════════════════════════════════════════════╝

## Watch Out For
- Using a plain `set`/`unordered_set` instead of a frequency map: `erase(x)` on the leftmost
  element wrongly drops `x` entirely even if another occurrence of `x` remains inside the
  window — corrupts future validity checks. Must decrement count and erase only at 0.
- `k > n`: `end-start+1 == k` never becomes true, so the whole validity/contraction block never
  runs — `maxans` stays at sentinel, returns 0. No crash, but worth tracing explicitly.
- `k == 1`: every single-element window is trivially "distinct" (map always size 1) — the
  answer degenerates to the max single element.
- Negative numbers: no change to the approach — sum and distinctness logic are unaffected.

## Dry Run
nums = [1,5,4,2,9,9,9], k=3
```
end=2: curr=10, freq={1,4,5} size3=k → valid, maxans=10 → contract: erase 1, curr=9
end=3: curr=11, freq={5,4,2} size3=k → valid, maxans=11 → contract: erase 5, curr=6
end=4: curr=15, freq={4,2,9} size3=k → valid, maxans=15 → contract: erase 4, curr=11
end=5: curr=20, freq={2,9:2} size2≠k → invalid → contract: erase 2, curr=18
end=6: curr=18, freq={9:3} size1≠k → invalid
return 15
```

## Boiler Plate Template
Fixed window, frequency-map distinctness check:

```cpp
long long maxSum(vector<int>& nums, int k) {
    long long maxans = LONG_MIN, curr = 0;
    unordered_map<int,int> freq;
    int start = 0;
    for (int end = 0; end < (int)nums.size(); end++) {
        curr += nums[end];
        freq[nums[end]]++;
        if (end - start + 1 == k) {
            if ((int)freq.size() == k) maxans = max(maxans, curr);
            curr -= nums[start];
            if (--freq[nums[start]] == 0) freq.erase(nums[start]);
            start++;
        }
    }
    return maxans == LONG_MIN ? 0 : maxans;
}
```
