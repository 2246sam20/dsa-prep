# Can Attend Meetings — Easy
Problem Link: https://leetcode.com/problems/meeting-rooms/
Solved Date: 2026-08-04
Pattern Tag: intervals
Time Spent: 8 min — wall-clock approx · target 15 min · ✅ under

## SRS Tracking
- Stage: 5
- Review Date: 2026-12-04
- Last Rating: Strong
- Review Count: 2
- Graduated: No

---

# Real World Analogy
- A person's meeting slots on their calendar — can they physically attend every one without being double-booked?

## Core Insight
Sorting by start time collapses the problem to checking each meeting only against the one immediately before it — no need to compare every pair.

## Approach
Sort intervals by start time. Walk through consecutive pairs; if the current meeting starts before the previous one ends, there's a conflict. If the scan finishes clean, every meeting is attendable.

## Mental Model

╔══════════════════════════════════════════╦══════════════════════════════════════════════════════╗
║ Decision                                 ║ Why                                                  ║
╠══════════════════════════════════════════╬══════════════════════════════════════════════════════╣
║ Sort by start time first                 ║ After sorting, only adjacent pairs can possibly overlap — turns an O(n²) all-pairs check into O(n) ║
║ Compare curr.start < prev.end (strict)   ║ Touching endpoints (curr.start == prev.end) are back-to-back, not overlapping                       ║
╚══════════════════════════════════════════╩══════════════════════════════════════════════════════╝

## Pseudocode
```
sort intervals by start time
for i = 1 to n-1:
    if intervals[i].start < intervals[i-1].end:
        return false
return true
```

## Complexity

### Time: O(n log n)

╔═══════════════════════╦════════════════╦══════════════════════════════════════════════╗
║ Component             ║ Cost           ║ Why                                          ║
╠═══════════════════════╬════════════════╬══════════════════════════════════════════════╣
║ Sort                  ║ O(n log n)     ║ Comparison sort on n intervals               ║
║ Linear scan           ║ O(n)           ║ Single pass comparing adjacent pairs          ║
║ Total                 ║ O(n log n)     ║ Sort dominates                                ║
╚═══════════════════════╩════════════════╩══════════════════════════════════════════════╝

### Space: O(1)

╔══════════════════╦══════════╦══════════════════════════════════════════════╗
║ Structure        ║ Size     ║ Why                                          ║
╠══════════════════╬══════════╬══════════════════════════════════════════════╣
║ In-place sort     ║ O(1)*    ║ No extra structures beyond sort's own internal stack (*std::sort is typically O(log n) stack space) ║
╚══════════════════╩══════════╩══════════════════════════════════════════════╝

### Why Optimal
Every interval must be inspected at least once (O(n) floor), and detecting overlaps without sorting first forces an O(n²) all-pairs comparison — sorting is what makes a single linear pass sufficient, so O(n log n) is optimal.

╔══════════════════════╦══════════════╦════════════════════════════════════════════╗
║ Algorithm / Approach ║ Time         ║ Note                                       ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ This solution        ║ O(n log n)   ║ Sort + single pass                          ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ Brute force           ║ O(n²)        ║ Compare every pair of intervals directly    ║
╚══════════════════════╩══════════════╩════════════════════════════════════════════╝

## Watch Out For
- Touching endpoints (`curr.start == prev.end`) are NOT overlapping — must use strict `<`
- Forgetting to sort first defeats the single-pass check entirely

## Dry Run
```
intervals = [(10,12),(6,9),(13,15)]
sorted    = [(6,9),(10,12),(13,15)]

i=1: (10,12) vs (6,9)   → 10 < 9?  No  → continue
i=2: (13,15) vs (10,12) → 13 < 12? No  → continue

Loop finishes → return true
```

## Boiler Plate Template
```cpp
bool canAttendMeetings(vector<vector<int>>& intervals) {
    sort(intervals.begin(), intervals.end());   // sorts by start (then end) by default
    for (int i = 1; i < intervals.size(); i++) {
        if (intervals[i][0] < intervals[i-1][1]) return false;
    }
    return true;
}
```
