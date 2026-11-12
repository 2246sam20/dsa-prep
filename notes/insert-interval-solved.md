# Insert Interval — Medium
Problem Link: https://leetcode.com/problems/insert-interval/
Solved Date: 2026-08-04
Pattern Tag: intervals
Time Spent: 42 min — wall-clock approx · target 30 min · ⚠️ over

## SRS Tracking
- Stage: 5
- Review Date: 2026-12-05
- Last Rating: Strong
- Review Count: 3
- Graduated: No

---

# Real World Analogy
- Slotting a new meeting into an already-conflict-free calendar — anything it touches gets absorbed into one block, everything else stays untouched.

## Core Insight
Since the input is already sorted and non-overlapping, a single linear pass naturally splits into three phases: intervals entirely before the new one (pass through), intervals overlapping it (absorb into a running merged interval), and intervals entirely after (pass through, after inserting the merged interval once).

## Approach
Track a `merged` interval starting as `newInterval`. Walk the sorted list once: while the current interval overlaps `merged`, expand `merged` to `[min(starts), max(ends)]`. The first time an interval no longer overlaps and lies fully after `merged`, insert `merged` then continue passing through the rest untouched. Everything before the overlap run is pushed through as-is.

## Mental Model

╔══════════════════════════════════════════╦══════════════════════════════════════════════════════╗
║ Decision                                 ║ Why                                                  ║
╠══════════════════════════════════════════╬══════════════════════════════════════════════════════╣
║ General overlap check: a[0]<=b[1] && a[1]>=b[0] ║ Works regardless of which interval starts first — needed since `merged` grows across the pass ║
║ Touching counts as overlap (`<=`/`>=`, not strict) ║ LC 57 merges adjacent intervals like [1,3]+[3,5]→[1,5] — differs from Can Attend Meetings, where touching was fine ║
║ Insert `merged` exactly once, on first non-overlap after an overlap run ║ Guarantees `merged` lands in sorted position without a second pass ║
╚══════════════════════════════════════════╩══════════════════════════════════════════════════════╝

## Pseudocode
```
merged = newInterval
ans = []
inserted = false
for each interval in intervals:
    if overlaps(merged, interval):
        merged = [min(merged.start, interval.start), max(merged.end, interval.end)]
    else if not inserted and merged.end < interval.start:
        ans.push(merged); ans.push(interval); inserted = true
    else:
        ans.push(interval)
if not inserted:
    ans.push(merged)
return ans
```

## Complexity

### Time: O(n)

╔═══════════════════════╦════════════════╦══════════════════════════════════════════════╗
║ Component             ║ Cost           ║ Why                                          ║
╠═══════════════════════╬════════════════╬══════════════════════════════════════════════╣
║ Single pass            ║ O(n)           ║ Input already sorted — no sort needed         ║
║ Total                 ║ O(n)           ║                                                ║
╚═══════════════════════╩════════════════╩══════════════════════════════════════════════╝

### Space: O(n)

╔══════════════════╦══════════╦══════════════════════════════════════════════╗
║ Structure        ║ Size     ║ Why                                          ║
╠══════════════════╬══════════╬══════════════════════════════════════════════╣
║ ans               ║ O(n)     ║ Output array holding up to n+1 intervals      ║
╚══════════════════╩══════════╩══════════════════════════════════════════════╝

### Why Optimal
Every interval must be read at least once (O(n) floor), and since the input is pre-sorted no sort is needed — O(n) is optimal.

╔══════════════════════╦══════════════╦════════════════════════════════════════════╗
║ Algorithm / Approach ║ Time         ║ Note                                       ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ This solution        ║ O(n)         ║ Single pass, exploits pre-sorted input       ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ Re-sort + merge-all   ║ O(n log n)   ║ Ignoring the pre-sorted guarantee            ║
╚══════════════════════╩══════════════╩════════════════════════════════════════════╝

## Watch Out For
- Touching endpoints DO count as overlap here (`<=`/`>=`) — opposite convention from Can Attend Meetings
- Must guard insertion with `!inserted` so `merged` is only placed once
- Passing `intervals`/`newInterval` by value copies the whole vector — prefer `const&` / `&`

## Dry Run
```
intervals = [[1,3],[7,9]], newInterval = [3,5]

merged = [3,5]
i=0: [1,3] vs merged[3,5] → overlap (3<=3 && 5>=1) → merged = [min(1,3), max(3,5)] = [1,5]
i=1: [7,9] vs merged[1,5] → no overlap (1<=9 true, 5>=7 false)
     !inserted && merged.end(5) < interval.start(7) → true → push [1,5], push [7,9], inserted=true

ans = [[1,5],[7,9]]
```
(Verified passing on HelloInterview.)

## Boiler Plate Template
```cpp
bool isOverlapping(vector<int>& a, vector<int>& b) {
    return a[0] <= b[1] && a[1] >= b[0];
}

vector<vector<int>> insertInterval(vector<vector<int>>& intervals, vector<int>& newInterval) {
    vector<int> merged = newInterval;
    vector<vector<int>> ans;
    bool inserted = false;
    for (int i = 0; i < intervals.size(); i++) {
        if (isOverlapping(merged, intervals[i])) {
            merged[0] = min(merged[0], intervals[i][0]);
            merged[1] = max(merged[1], intervals[i][1]);
        } else if (!inserted && merged[1] < intervals[i][0]) {
            ans.push_back(merged);
            ans.push_back(intervals[i]);
            inserted = true;
        } else {
            ans.push_back(intervals[i]);
        }
    }
    if (!inserted) ans.push_back(merged);
    return ans;
}
```
