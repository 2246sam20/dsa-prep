# Non-Overlapping Intervals — Medium
Problem Link: https://leetcode.com/problems/non-overlapping-intervals/
Solved Date: 2026-11-12
Pattern Tag: intervals / greedy-sort-by-end
Time Spent: 38 min — wall-clock approx · target 30 min · ⚠️ over

## SRS Tracking
- Stage: 3
- Review Date: 2026-12-09
- Last Rating: Strong
- Review Count: 2
- Graduated: No

---

# Real World Analogy
- Booking back-to-back talks in one hall: when two talks clash, keep the one that finishes first — it frees the hall soonest for everything still to come.

## Core Insight
Removing the fewest intervals = keeping the most. Sort by END time; when two intervals clash, keep the one that ends earlier because it leaves the most room for the rest.

## Approach
Sort by end time. Hold `prev` (the last kept interval). For each next interval: if it starts before `prev` ends, it overlaps → drop it (`cnt++`, `prev` unchanged, since `prev` has the earlier end). Otherwise keep it (`prev = curr`). `cnt` is the answer.

## Mental Model

╔══════════════════════════════════════════╦══════════════════════════════════════════════════════╗
║ Decision                                 ║ Why                                                  ║
╠══════════════════════════════════════════╬══════════════════════════════════════════════════════╣
║ Sort by END, not start                   ║ Earliest end leaves the most room; sorting by start lets one long interval block many short ones ║
║ On overlap, drop `curr`, keep `prev`     ║ Sorted by end ⇒ prev.end <= curr.end, so prev is the safer keep ║
║ Overlap test: curr.start < prev.end      ║ Strict `<` — touching endpoints ([1,2],[2,3]) are NOT an overlap here ║
║ Answer = dropped count                   ║ n - (max kept) = number removed                      ║
╚══════════════════════════════════════════╩══════════════════════════════════════════════════════╝

## Pseudocode
```
sort intervals by end
prev = intervals[0]; cnt = 0
for each curr from index 1:
    if curr.start < prev.end:   // overlap
        cnt++                   // drop curr, prev stays
    else:
        prev = curr             // keep curr
return cnt
```

## Complexity

### Time: O(n log n)

╔═══════════════════════╦════════════════╦══════════════════════════════════════════════╗
║ Component             ║ Cost           ║ Why                                          ║
╠═══════════════════════╬════════════════╬══════════════════════════════════════════════╣
║ Sort by end           ║ O(n log n)     ║ Comparison sort over n intervals              ║
║ Single scan           ║ O(n)           ║ One pass, O(1) work per interval              ║
║ Total                 ║ O(n log n)     ║ Sort dominates                                ║
╚═══════════════════════╩════════════════╩══════════════════════════════════════════════╝

### Space: O(log n)

╔══════════════════╦══════════╦══════════════════════════════════════════════╗
║ Structure        ║ Size     ║ Why                                          ║
╠══════════════════╬══════════╬══════════════════════════════════════════════╣
║ std::sort stack  ║ O(log n) ║ Introsort recursion depth; sorts in place    ║
║ prev, cnt        ║ O(1)     ║ Scalars only                                  ║
╚══════════════════╩══════════╩══════════════════════════════════════════════╝

### Why Optimal
Sorting is needed to compare neighbours cheaply, so O(n log n) is the floor for this approach.

╔══════════════════════╦══════════════╦════════════════════════════════════════════╗
║ Algorithm / Approach ║ Time         ║ Note                                       ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ This solution        ║ O(n log n)   ║ Greedy: sort by end, keep earliest end       ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ Sort by start + DP   ║ O(n²)        ║ Longest chain of compatible intervals; slower ║
╚══════════════════════╩══════════════╩════════════════════════════════════════════╝

## Watch Out For
- TRAP: a heap / max-overlap count (meeting-rooms style) measures concurrency, NOT removals. Chain [1,3],[2,5],[4,7],[6,9],[8,11],[10,13] has max overlap 2 but needs 3 removals.
- Touching endpoints are fine here (`<`, not `<=`) — same convention as Can Attend Meetings, opposite of Insert Interval.
- On overlap, do NOT move `prev` — keeping the earlier end is the whole greedy argument.
- `std::sort` mutates the caller's input in place.
- Duplicates ([2,3],[2,3]) and contained intervals ([1,5]) all fall out of the same `<` check.

## Dry Run
```
intervals = [[1,5],[2,3],[3,4],[5,6],[1,2],[2,3]]
sorted by end: [1,2] [2,3] [2,3] [3,4] [1,5] [5,6]

prev=[1,2], cnt=0
[2,3]: 2 < 2? no  → keep, prev=[2,3]
[2,3]: 2 < 3? yes → drop, cnt=1
[3,4]: 3 < 3? no  → keep, prev=[3,4]
[1,5]: 1 < 4? yes → drop, cnt=2
[5,6]: 5 < 4? no  → keep

answer = 2
```
(Dry run done by user. Code passed on HelloInterview.)

## Boiler Plate Template
```cpp
int eraseOverlapIntervals(vector<vector<int>>& intervals) {
    if (intervals.empty()) return 0;
    sort(intervals.begin(), intervals.end(),
         [](const vector<int>& a, const vector<int>& b) { return a[1] < b[1]; });

    int prevEnd = intervals[0][1];
    int cnt = 0;
    for (int i = 1; i < (int)intervals.size(); i++) {
        if (intervals[i][0] < prevEnd) cnt++;       // overlap → drop curr
        else prevEnd = intervals[i][1];             // keep curr
    }
    return cnt;                                      // min removals
}
```
