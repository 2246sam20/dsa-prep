# Path With Minimum Effort — Medium
Problem Link: https://leetcode.com/problems/path-with-minimum-effort/  (HelloInterview: https://www.hellointerview.com/learn/code/graphs/path-minimum-effort)
Solved Date: 2026-11-04
Pattern Tag: dijkstra / bottleneck-max-edge
Time Spent: 33 min — wall-clock approx · target 30 min · ⚠️ over

## SRS Tracking
- Stage: 3
- Review Date: 2026-11-18
- Last Rating: Strong
- Review Count: 1
- Graduated: No

---

# Real World Analogy
Hiking across hills: you don't care how long the trail is, only about the single steepest scramble on it. You keep extending whichever route has had the gentlest "worst climb" so far, and the first time you reach a spot, that is the gentlest worst climb possible to it.

## Core Insight
Dijkstra only needs a cost that never decreases as the path grows. `max(worst step so far, this step)` is such a cost, so swap Dijkstra's `sum` for `max` and the "first pop is final" guarantee still holds.

## Approach
Treat each cell as a node and each 4-direction move as an edge weighing `|h[a]-h[b]|`. Run Dijkstra from (0,0) with a min-heap on `{effort, x, y}`. Relaxing a neighbour costs `max(popped effort, edge weight)`; push only if that beats the neighbour's best. The first time the bottom-right cell is popped, its effort is the answer.

## Mental Model

╔══════════════════════════════════════════╦══════════════════════════════════════════════════════╗
║ Decision                                 ║ Why                                                  ║
╠══════════════════════════════════════════╬══════════════════════════════════════════════════════╣
║ Cell = node, 4-dir move = edge           ║ Implicit grid graph; no adjacency list needed        ║
║ Edge weight = |h[a] - h[b]|              ║ Effort of one step                                   ║
║ Path cost = MAX edge, not SUM            ║ Problem defines effort as the hardest single step    ║
║ new = max(popped effort, edge weight)    ║ Bottleneck update; monotone non-decreasing, so       ║
║                                          ║ Dijkstra's greedy argument still holds               ║
║ Min-heap on effort                       ║ Always extend the path with the smallest worst-step  ║
║ First pop of a cell is final             ║ Any other route arrives with effort >= popped one    ║
║ Push only if new < effort[nbr]           ║ Only strictly better routes are worth exploring      ║
║ Stale-pop skip (d > effort[x][y])        ║ Optional: relaxations of stale entries fail anyway,  ║
║                                          ║ it just saves wasted work                            ║
║ Return when dest popped                  ║ Dijkstra finalizes dest at first pop                 ║
╚══════════════════════════════════════════╩══════════════════════════════════════════════════════╝

## Pseudocode
```
effort[*][*] = INF; effort[0][0] = 0
heap = min-heap of {effort, x, y}; push {0, 0, 0}
while heap not empty:
  (d, x, y) = pop
  if (x, y) is destination: return d
  (optional) if d > effort[x][y]: continue      # stale
  for each of 4 neighbours (nx, ny) in bounds:
    new_d = max(d, |h[x][y] - h[nx][ny]|)
    if new_d < effort[nx][ny]:
      effort[nx][ny] = new_d
      push {new_d, nx, ny}
```

## Complexity

### Time: O(nm · log(nm))

╔═══════════════════════╦════════════════╦══════════════════════════════════════════════╗
║ Component             ║ Cost           ║ Why                                          ║
╠═══════════════════════╬════════════════╬══════════════════════════════════════════════╣
║ Heap pushes           ║ O(nm)          ║ One push per SUCCESSFUL relaxation; a cell   ║
║                       ║                ║ has ≤ 4 incoming edges → ≤ ~4nm pushes       ║
║                       ║                ║ (bounded by edges, NOT by path length)       ║
║ Each push / pop       ║ O(log nm)      ║ Heap size ≤ ~4nm = O(nm)                     ║
║ Neighbour scans       ║ O(nm)          ║ 4 per popped entry                           ║
║ Total                 ║ O(nm log nm)   ║ E log E with E = O(nm)                       ║
╚═══════════════════════╩════════════════╩══════════════════════════════════════════════╝

### Space: O(nm)

╔══════════════════╦══════════╦══════════════════════════════════════════════╗
║ Structure        ║ Size     ║ Why                                          ║
╠══════════════════╬══════════╬══════════════════════════════════════════════╣
║ effort[][]       ║ O(nm)    ║ One slot per cell                            ║
║ Heap             ║ O(nm)    ║ ≤ ~4nm entries incl. stale ones              ║
╚══════════════════╩══════════╩══════════════════════════════════════════════╝

### Why Optimal
Dijkstra on an O(nm)-edge graph is the standard answer; the heap's log factor is the price of ordering by effort.

╔══════════════════════╦══════════════════╦════════════════════════════════════════════╗
║ Algorithm / Approach ║ Time             ║ Note                                       ║
╠══════════════════════╬══════════════════╬════════════════════════════════════════════╣
║ This solution        ║ O(nm log nm)     ║ Dijkstra with max-edge cost                ║
╠══════════════════════╬══════════════════╬════════════════════════════════════════════╣
║ Binary search on     ║ O(nm log R)      ║ R = max height range; BFS/DFS checks "can  ║
║ effort + BFS         ║                  ║ reach dest using steps <= mid"             ║
╠══════════════════════╬══════════════════╬════════════════════════════════════════════╣
║ Union-Find, edges    ║ O(nm log nm)     ║ Sort edges by weight, union until (0,0)    ║
║ sorted by weight     ║                  ║ and dest connect; last edge = answer      ║
╚══════════════════════╩══════════════════╩════════════════════════════════════════════╝

## Watch Out For
- Cost is `max(d, edge)`, NOT `d + edge` — the one-line change from standard Dijkstra.
- Compute `new_d` from the POPPED `d`, not from `effort[x][y]` (they differ for stale entries).
- Add the stale-pop skip (`if (d > effort[x][y]) continue;`) — correct without it, but entries get reprocessed.
- Single cell grid → answer 0; the pop of (0,0) is also the destination.
- Push-time check ("only if better") does NOT drop stale entries — they were valid when pushed. Pop-time check does.

## Dry Run
Grid `[[1,3,5],[2,8,4]]`, start (0,0), dest (1,2). Answer 2.

```
init     effort(0,0)=0  heap={(0,0,0)}
pop (0,0,0): (0,1)=3 → max(0,2)=2 push · (1,0)=2 → max(0,1)=1 push
pop (1,1,0): (1,1)=8 → max(1,6)=6 push
pop (2,0,1): (0,2)=5 → max(2,2)=2 push · (1,1)=8 → max(2,5)=5 < 6 → improve, push
             (6,1,1) is now STALE (stays in heap)
pop (2,0,2): (1,2)=4 → max(2,1)=2 push
pop (2,1,2): destination → return 2
```

## Boiler Plate Template
Dijkstra on an implicit grid with bottleneck (max-edge) cost, C++. Use when path cost = worst single step.

```cpp
using ti = tuple<int,int,int>;
int n = g.size(), m = g[0].size();
vector<pair<int,int>> dirs = {{0,1},{1,0},{-1,0},{0,-1}};
vector<vector<int>> effort(n, vector<int>(m, INT_MAX));
priority_queue<ti, vector<ti>, greater<ti>> pq;   // {effort, x, y}
pq.push({0, 0, 0});
effort[0][0] = 0;
while (!pq.empty()) {
    auto [d, x, y] = pq.top(); pq.pop();
    if (d > effort[x][y]) continue;               // stale entry
    if (x == n-1 && y == m-1) return d;
    for (auto& [dx, dy] : dirs) {
        int nx = x + dx, ny = y + dy;
        if (nx < 0 || ny < 0 || nx >= n || ny >= m) continue;
        int nd = max(d, abs(g[x][y] - g[nx][ny])); // MAX, not +
        if (nd < effort[nx][ny]) {
            effort[nx][ny] = nd;
            pq.push({nd, nx, ny});
        }
    }
}
return -1;
```
