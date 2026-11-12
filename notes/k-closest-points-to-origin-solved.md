---

# K Closest Points to Origin — Medium
Problem Link: https://leetcode.com/problems/k-closest-points-to-origin/
Solved Date: 2026-08-20
Pattern Tag: heap
Time Spent: 20 min — wall-clock approx · target 30 min · ✅ under

## SRS Tracking
- Stage: 5
- Review Date: 2026-12-05
- Last Rating: Strong
- Review Count: 2
- Graduated: No

---

# Real World Analogy
- A bouncer keeps only the K closest fans to the stage. Every new fan is let in, but the
  moment the crowd exceeds K, the person **farthest** from the stage gets kicked out. Whoever
  remains at the end is the K nearest.

## Core Insight
To keep the K *smallest* distances, use a **max-heap of size K** — the top is the current
worst (farthest) of your keepers, so a new point only survives by evicting it.

## Approach
Compute each point's squared distance from origin (skip sqrt — ordering is identical). Push
`(dist, index)` into a max-heap; whenever the heap exceeds K, pop the top (the farthest). After
one pass the heap holds exactly the K closest — drain it into the answer.

## Mental Model

╔══════════════════════════════════════════╦══════════════════════════════════════════════════════╗
║ Decision                                 ║ Why                                                  ║
╠══════════════════════════════════════════╬══════════════════════════════════════════════════════╣
║ Max-heap (not min-heap)                  ║ Keeping K SMALLEST → evict the largest → top = max   ║
║ Cap heap at K (push-then-pop-if-over)    ║ O(n log k) instead of O(n log n) full sort           ║
║ Store dist² not sqrt(dist)               ║ Monotonic → same order, no float, no overflow risk   ║
║ Store index (not the point)              ║ Cheap payload; look up points[index] at the end      ║
╚══════════════════════════════════════════╩══════════════════════════════════════════════════════╝

## Pseudocode
```
maxHeap of (dist, index)          // C++ priority_queue is max-heap by default
for i in 0..n-1:
    d = x*x + y*y                 // squared distance, use long long
    push (d, i)
    if heap.size() > k:
        pop                       // removes the farthest of the current keepers
ans = []
while heap not empty:
    ans.push_back(points[heap.top().index]); pop
return ans
```

## Complexity

### Time: O(n log k)

╔═══════════════════════╦════════════════╦══════════════════════════════════════════════╗
║ Component             ║ Cost           ║ Why                                          ║
╠═══════════════════════╬════════════════╬══════════════════════════════════════════════╣
║ Per point push+pop    ║ O(log k)       ║ Heap capped at k+1 elements                  ║
║ Over n points         ║ O(n log k)     ║ One push + at most one pop each              ║
║ Drain heap            ║ O(k log k)     ║ Dominated by the loop above                  ║
║ Total                 ║ O(n log k)     ║ Beats O(n log n) sort when k ≪ n            ║
╚═══════════════════════╩════════════════╩══════════════════════════════════════════════╝

### Space: O(k)

╔══════════════════╦══════════╦══════════════════════════════════════════════╗
║ Structure        ║ Size     ║ Why                                          ║
╠══════════════════╬══════════╬══════════════════════════════════════════════╣
║ Heap             ║ O(k)     ║ Never holds more than k+1 pairs              ║
╚══════════════════╩══════════╩══════════════════════════════════════════════╝

### Why Optimal
Heap gives O(n log k) with guaranteed bounds and no input mutation; Quickselect can hit O(n)
average but is O(n²) worst-case and reorders the array — heap is the safer interview default.

╔══════════════════════╦══════════════╦════════════════════════════════════════════╗
║ Algorithm / Approach ║ Time         ║ Note                                       ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ This solution (heap) ║ O(n log k)   ║ Bounded, stable, no input mutation         ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ Sort all by dist     ║ O(n log n)   ║ Simplest; wasteful when k ≪ n              ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ Quickselect          ║ O(n) avg     ║ O(n²) worst; partitions/reorders input     ║
╚══════════════════════╩══════════════╩════════════════════════════════════════════╝

## Watch Out For
- `priority_queue` in C++ is a **MAX-heap by default** — exactly right here. Flipping to a
  min-heap (`greater<>`) would keep the K farthest instead. Getting this backwards is the classic bug.
- Use `long long` for `x*x + y*y` (safe habit; up to ~2e8 fits int but don't rely on it).
- Compare **squared** distances — never sqrt.
- `pq.size() > k`: `size()` is unsigned; for `k ≥ 0` it's fine, but cast to `(int)` to silence the warning.

## Dry Run
points = [[1,3],[-2,2],[5,8],[0,1]], k = 2   (dist²: 10, 8, 89, 1)

| i | point | d² | action | heap (top=max) |
|---|-------|----|--------|-----|
| 0 | [1,3]  | 10 | push | {10,0} |
| 1 | [-2,2] | 8  | push | {10,0},{8,1} |
| 2 | [5,8]  | 89 | push → size 3 > 2 → pop 89 | {10,0},{8,1} |
| 3 | [0,1]  | 1  | push → size 3 > 2 → pop 10 | {8,1},{1,3} |

Drain → ans = [[-2,2],[0,1]]  ✅ (closest two: d²=8 and d²=1)

## Boiler Plate Template
Size-K max-heap to keep the K smallest by some key (here: squared distance).

```cpp
vector<vector<int>> kClosest(vector<vector<int>> points, int k) {
    priority_queue<pair<long long, int>> pq;   // max-heap on distance
    for (int i = 0; i < (int)points.size(); i++) {
        long long x = points[i][0], y = points[i][1];
        long long dist = x * x + y * y;        // squared distance, no sqrt
        pq.push({dist, i});
        if ((int)pq.size() > k) pq.pop();      // evict the farthest keeper
    }
    vector<vector<int>> ans;
    while (!pq.empty()) {
        ans.push_back(points[pq.top().second]);
        pq.pop();
    }
    return ans;
}
```
