# Meeting Rooms II — Medium
Problem Link: https://leetcode.com/problems/meeting-rooms-ii/
Solved Date: 2026-11-19
Pattern Tag: intervals / min-heap-of-end-times
Time Spent: 50 min — self-reported focus (77 min wall-clock) · target 30 min · ⚠️ over

## SRS Tracking
- Stage: 2
- Review Date: 2026-11-30
- Last Rating: Strong
- Review Count: 1
- Graduated: No

---

# Real World Analogy
- A hotel front desk: each arriving guest gets a room that has already been vacated if one exists (the one that frees up earliest), otherwise a new room is opened. Rooms opened = answer.

## Recognition
- Recognition cue: "minimum number of conference rooms required" — the answer is the peak number of meetings running at the same time.
- Confusable with: Can Attend Meetings (boolean, adjacent-pair check) and Non-Overlapping Intervals (greedy removal). Here nothing is removed or rejected; we need the max concurrency count, so we must track *all* rooms in use, not just the previous meeting.

## Core Insight
To reuse rooms, you only ever need the room that frees up earliest, which is the smallest end time among rooms in use, so a min-heap of end times answers "can I reuse a room?" in O(1).

## Approach
Sort meetings by start time. For each meeting, free every room whose end time is ≤ the new start, then occupy a room by pushing the new end time. The largest heap size seen is the number of rooms needed.

## Mental Model

╔══════════════════════════════════════╦══════════════════════════════════════════════════════════╗
║ Decision                             ║ Why                                                      ║
╠══════════════════════════════════════╬══════════════════════════════════════════════════════════╣
║ Sort by start time                   ║ Meetings arrive in chronological order, like a sweep     ║
║ Min-heap keyed on end time           ║ Earliest-freeing room is the only reuse candidate        ║
║ Pop while top <= new start           ║ Half-open [s, e): end == start is back-to-back, reusable ║
║ Answer = max heap size               ║ Heap size = rooms in use right now; peak = min rooms     ║
╚══════════════════════════════════════╩══════════════════════════════════════════════════════════╝

## Pseudocode
```
sort intervals by start
minHeap of end times; rooms = 0
for each interval:
    while heap not empty and heap.top <= interval.start:
        pop
    push interval.end
    rooms = max(rooms, heap.size)
return rooms
```

## Complexity

### Time: O(n log n)

╔═══════════════════════╦════════════════╦══════════════════════════════════════════════╗
║ Component             ║ Cost           ║ Why                                          ║
╠═══════════════════════╬════════════════╬══════════════════════════════════════════════╣
║ Sort                  ║ O(n log n)     ║ Comparison sort on n intervals               ║
║ n pushes + ≤n pops    ║ O(n log n)     ║ Each heap op is O(log n), not O(1)           ║
║ Total                 ║ O(n log n)     ║ Both terms are n log n                       ║
╚═══════════════════════╩════════════════╩══════════════════════════════════════════════╝

### Space: O(n)

╔══════════════════╦══════════╦══════════════════════════════════════════════╗
║ Structure        ║ Size     ║ Why                                          ║
╠══════════════════╬══════════╬══════════════════════════════════════════════╣
║ Min-heap         ║ O(n)     ║ Worst case all meetings overlap              ║
╚══════════════════╩══════════╩══════════════════════════════════════════════╝

### Why Optimal
Sorting dominates and comparison sorting is Ω(n log n); the heap adds no asymptotic cost.

╔══════════════════════╦══════════════╦════════════════════════════════════════════╗
║ Algorithm / Approach ║ Time         ║ Note                                       ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ This solution        ║ O(n log n)   ║ Sort by start + min-heap of end times      ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ Two sorted arrays    ║ O(n log n)   ║ Sort starts and ends separately, two       ║
║ (starts / ends)      ║              ║ pointers, no heap                          ║
╚══════════════════════╩══════════════╩════════════════════════════════════════════╝

## Watch Out For
- Boundary: `top <= start` (not `<`). `[1,2]` and `[2,4]` share a room.
- Heap ops are O(log n) each; "n pushes and pops" is O(n log n), not O(n) (slip made in this session).
- `pq.size()` is `size_t`; cast to `int` when using `max`.
- Sorting the whole vector sorts by start, then end; that is fine here.

## Dry Run
Input `[[0,30],[5,10],[15,20],[10,25],[20,22]]`, sorted by start: `[0,30] [5,10] [10,25] [15,20] [20,22]`

| Meeting | Heap before | Action | Heap after | rooms |
|---|---|---|---|---|
| [0,30] | {} | push 30 | {30} | 1 |
| [5,10] | {30} | 30 > 5, push 10 | {10,30} | 2 |
| [10,25] | {10,30} | 10 ≤ 10 pop; push 25 | {25,30} | 2 |
| [15,20] | {25,30} | 25 > 15, push 20 | {20,25,30} | 3 |
| [20,22] | {20,25,30} | 20 ≤ 20 pop; push 22 | {22,25,30} | 3 |

Answer: 3. (Session note: first dry run was done in unsorted order; it still gave 3 but contradicted the stated sort step.)

## Boiler Plate Template
Min-heap of end times for "minimum resources for overlapping intervals":

```cpp
int minMeetingRooms(vector<vector<int>>& intervals) {
    sort(intervals.begin(), intervals.end());                 // by start
    priority_queue<int, vector<int>, greater<int>> pq;        // min-heap of end times
    int rooms = 0;
    for (auto& iv : intervals) {
        while (!pq.empty() && pq.top() <= iv[0]) pq.pop();    // free rooms already ended
        pq.push(iv[1]);                                       // occupy a room
        rooms = max(rooms, (int)pq.size());                   // peak concurrency
    }
    return rooms;
}
```
