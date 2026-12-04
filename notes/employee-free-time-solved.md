# Employee Free Time — Hard
Problem Link: https://leetcode.com/problems/employee-free-time/
Solved Date: 2026-11-18
Pattern Tag: intervals / merge-then-gap
Time Spent: 20 min — wall-clock approx · target 45 min · ✅ under

## SRS Tracking
- Stage: 3
- Review Date: 2026-12-09
- Last Rating: Strong
- Review Count: 1
- Graduated: No

---

# Real World Analogy
- Finding a meeting slot for a team: pile every person's busy blocks onto one shared calendar, merge the blocks that overlap, and whatever white space sits between two merged blocks is time everyone is free.

## Recognition
- Recognition cue: "return the list of finite intervals representing common, positive-length free time for all employees" — intervals plus "free time" means find the gaps between merged busy blocks.
- Confusable with: Merge Intervals (it returns the merged blocks, this returns the gaps) and a K-way merge / heap (the schedules are already sorted, but one flat sort is simpler and still correct). The word "finite" rules out free time before the first start and after the last end.

## Core Insight
Everyone is free exactly where NO employee is busy, so flatten all busy intervals into one list, merge the overlaps, and the gaps between consecutive merged blocks are the answer.

## Approach
Copy every employee's intervals into one list and sort by start. Sweep with a running `merged` block: if the next interval starts at or before `merged` ends, extend `merged`; otherwise the stretch from `merged.end` to `curr.start` is a free gap, so record it and restart `merged` at `curr`.

## Mental Model

╔══════════════════════════════════════════╦══════════════════════════════════════════════════════╗
║ Decision                                 ║ Why                                                  ║
╠══════════════════════════════════════════╬══════════════════════════════════════════════════════╣
║ Flatten all employees into one list      ║ Employee identity doesn't matter, only "someone busy"  ║
║ Sort by start                            ║ Overlaps then sit next to each other, one pass merges ║
║ Overlap test: curr.start <= merged.end   ║ `<=` merges touching intervals, so no zero-length gap ║
║ Gap = [merged.end, curr.start]           ║ Only recorded when the next block starts strictly after ║
║ Never record before first / after last   ║ Those gaps are infinite, the problem asks for finite  ║
╚══════════════════════════════════════════╩══════════════════════════════════════════════════════╝

## Pseudocode
```
flatten all employees' intervals into one list
sort by start
merged = intervals[0]
for each curr from index 1:
    if curr.start <= merged.end:
        merged.end = max(merged.end, curr.end)   // extend
    else:
        ans.add([merged.end, curr.start])        // free gap
        merged = curr                            // start new block
return ans
```

## Complexity

### Time: O(N log N)   (N = total intervals across all employees)

╔═══════════════════════╦════════════════╦══════════════════════════════════════════════╗
║ Component             ║ Cost           ║ Why                                          ║
╠═══════════════════════╬════════════════╬══════════════════════════════════════════════╣
║ Flatten (copy)        ║ O(N)           ║ Each interval copied once                     ║
║ Sort by start         ║ O(N log N)     ║ Comparison sort over N intervals              ║
║ Single scan           ║ O(N)           ║ One pass, O(1) work per interval              ║
║ Total                 ║ O(N log N)     ║ Sort dominates                                ║
╚═══════════════════════╩════════════════╩══════════════════════════════════════════════╝

### Space: O(N)

╔══════════════════╦══════════╦══════════════════════════════════════════════╗
║ Structure        ║ Size     ║ Why                                          ║
╠══════════════════╬══════════╬══════════════════════════════════════════════╣
║ Flattened list   ║ O(N)     ║ Copy of every interval                        ║
║ Sort stack       ║ O(log N) ║ Introsort recursion depth                     ║
║ Answer           ║ O(N)     ║ At most N-1 gaps                              ║
╚══════════════════╩══════════╩══════════════════════════════════════════════╝

### Why Optimal
Every interval must be read at least once, and the gaps depend on global ordering, so O(N log N) by sorting is the standard bound; the sorted per-employee lists allow a min-heap K-way merge in O(N log K), which wins only when K (employees) is much smaller than N.

╔══════════════════════╦══════════════╦════════════════════════════════════════════╗
║ Algorithm / Approach ║ Time         ║ Note                                       ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ This solution        ║ O(N log N)   ║ Flatten + sort + sweep, simplest to write   ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ Min-heap K-way merge ║ O(N log K)   ║ Uses the per-employee sorted order, more code ║
╚══════════════════════╩══════════════╩════════════════════════════════════════════╝

## Watch Out For
- `<=` in the overlap test, so touching intervals (`[1,3]`, `[3,5]`) merge and never produce a zero-length gap.
- Update `merged.end` with `max`, not assignment: a long interval can swallow later shorter ones (`[4,10]` then `[5,6]`).
- Flattening slip in the dry run: copy every interval exactly as given (employee 2's `[1,3]` was written as `[3,4]`).
- Only record gaps between merged blocks, never before the first start or after the last end.

## Dry Run
schedule = [[[1,2],[5,6]], [[1,3]], [[4,10]]]
- Flatten + sort: [1,2] [1,3] [4,10] [5,6]
- merged = [1,2]
- curr [1,3]: 1 <= 2, overlap, merged = [1,3]
- curr [4,10]: 4 > 3, gap [3,4], merged = [4,10]
- curr [5,6]: 5 <= 10, overlap, merged stays [4,10]
- Answer: [[3,4]]

## Boiler Plate Template
Merge-then-gap sweep (C++). Swap the else-branch body to get plain Merge Intervals (push `merged` instead of the gap).

```cpp
vector<vector<int>> employeeFreeTime(vector<vector<vector<int>>>& schedule) {
    vector<vector<int>> intervals;
    for (auto& emp : schedule)
        intervals.insert(intervals.end(), emp.begin(), emp.end());   // flatten
    sort(intervals.begin(), intervals.end());                        // by start
    vector<vector<int>> ans;
    vector<int> merged = intervals[0];
    for (int i = 1; i < (int)intervals.size(); i++) {
        if (intervals[i][0] <= merged[1])
            merged[1] = max(merged[1], intervals[i][1]);             // extend block
        else {
            ans.push_back({merged[1], intervals[i][0]});             // free gap
            merged = intervals[i];                                   // new block
        }
    }
    return ans;
}
```
