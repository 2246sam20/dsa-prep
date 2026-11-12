# Minimum Knight Moves — Medium
Problem Link: https://leetcode.com/problems/minimum-knight-moves/ (HelloInterview: https://www.hellointerview.com/learn/code/breadth-first-search/minimum-knight-moves)
Solved Date: 2026-10-16
Pattern Tag: bfs / shortest-path-implicit-graph
Time Spent: 34 min — wall-clock approx · target 30 min · ⚠️ over

## SRS Tracking
- Stage: 4
- Review Date: 2026-11-26
- Last Rating: Strong
- Review Count: 4
- Graduated: No

---

# Real World Analogy
A rumor spreading on an endless grid of houses: each round, everyone who knows it tells the 8 houses a knight's jump away. The round in which it first reaches your house is the minimum number of hops.

## Core Insight
Every move costs 1, so "fewest moves" is a shortest path in an unweighted graph whose nodes are cells and whose edges are the 8 knight jumps. The first time BFS reaches the target is the answer.

## Approach
Start BFS from (0,0), one level per move. From each cell push all 8 jump targets that are not yet visited, marking them visited on push. Return the level count when the target is popped. The board is infinite, so there is no bounds check, only `visited`.

## Mental Model

╔══════════════════════════════════════════╦══════════════════════════════════════════════════════╗
║ Decision                                 ║ Why                                                  ║
╠══════════════════════════════════════════╬══════════════════════════════════════════════════════╣
║ BFS, not DFS                             ║ Unweighted edges → first arrival = shortest path     ║
║ Nodes = (x,y) cells, edges = 8 jumps     ║ Graph is implicit: generated from dirs, never built  ║
║ Level-by-level (snapshot q.size())       ║ Level index = move count, no depth stored per cell   ║
║ visited set, mark on PUSH                ║ Infinite board → without it cells repeat forever     ║
║ set<pair>, not 2D array                  ║ Coordinates are negative / unbounded                 ║
║ NO bounds check                          ║ Board is infinite; path may overshoot then return    ║
╚══════════════════════════════════════════╩══════════════════════════════════════════════════════╝

## Pseudocode
```
if target is origin → 0 (handled naturally: popped at level 0)
q = [(0,0)], visited = {(0,0)}, moves = 0
while q not empty:
  repeat q.size() times:            // one level
    (cx,cy) = pop front
    if (cx,cy) == target → return moves
    for each of 8 jumps (dx,dy):
      n = (cx+dx, cy+dy)
      if n not in visited: visited.add(n); push n
  moves++
```

## Complexity

### Time: O(d² log d) with ordered set · O(d²) with unordered_set + pair hash
d = max(|x|,|y|)

╔═══════════════════════╦════════════════╦══════════════════════════════════════════════╗
║ Component             ║ Cost           ║ Why                                          ║
╠═══════════════════════╬════════════════╬══════════════════════════════════════════════╣
║ Cells visited V       ║ O(d²)          ║ ~d/2..d levels; region spans O(d) each axis  ║
║ Edges per cell        ║ 8 = O(1)       ║ so E = 8V, O(V+E) = O(V)                     ║
║ visited lookup (set)  ║ O(log V)       ║ ordered set; hash set → O(1) average         ║
║ Total                 ║ O(d² log d)    ║ V cells × O(log V) lookups, log V = O(log d) ║
╚═══════════════════════╩════════════════╩══════════════════════════════════════════════╝

### Space: O(d²)

╔══════════════════╦══════════╦══════════════════════════════════════════════╗
║ Structure        ║ Size     ║ Why                                          ║
╠══════════════════╬══════════╬══════════════════════════════════════════════╣
║ visited set      ║ O(d²)    ║ every explored cell is stored                ║
║ queue            ║ O(d)     ║ one frontier ring, subset of visited         ║
╚══════════════════╩══════════╩══════════════════════════════════════════════╝

### Why Optimal
Shortest path on an unweighted graph needs BFS-style exploration; the closed-form / symmetry tricks only shrink the constant (or give O(1) via math), they don't change the BFS idea.

╔══════════════════════╦══════════════╦════════════════════════════════════════════╗
║ Algorithm / Approach ║ Time         ║ Note                                       ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ This solution        ║ O(d² log d)  ║ plain BFS over all 4 quadrants             ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ BFS + abs(x),abs(y)  ║ O(d²)        ║ symmetry → search quadrant 1 only, prune   ║
║ + bound ≥ -2         ║              ║ cells with coord < -2 (can leave and return)║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ Closed-form / DP     ║ O(1) / O(xy) ║ interview overkill; needs case analysis    ║
╚══════════════════════╩══════════════╩════════════════════════════════════════════╝

## Watch Out For
- Board is INFINITE: do not invent bounds. Example 2's optimal path overshoots to (6,3) before returning to (4,4).
- `visited` is mandatory; mark on PUSH (not pop) so a cell is never queued twice.
- Double-check the 8 jumps: (±1,±2) and (±2,±1). Typo'd `{-1,-1}` in the trace, `{-2,1}` was missing.
- C++: `unordered_set<pair<int,int>>` has no default hash → use `set<pair<int,int>>`, a custom hash, or encode as a single key.
- Complexity in terms of the input: visited region is a 2D area O(d²), NOT "8·d" (8 is branching per cell, not growth).
- Snapshot `q.size()` before the inner loop; increment `moves` after the level.

## Dry Run
Target (2,1):
```
moves=0  q=[(0,0)]                       visited={(0,0)}
pop (0,0) ≠ target → push all 8 jumps: (2,1),(2,-1),(1,2),(1,-2),(-1,2),(-1,-2),(-2,1),(-2,-1)
moves=1  level of 8; pop (2,1) == target → return 1
```
Level 2 from (2,1): its jumps include (0,0) (visited → skipped), (4,2), (3,3), (4,0), (0,2), (1,-1), (3,-1), (0,0)…, so visited stops back-edges.

## Boiler Plate Template
Reuse for: shortest path / min steps on an implicit graph (infinite or huge board, state-space BFS, word ladder style).

```cpp
int minSteps(int x, int y) {
    static const vector<pair<int,int>> dirs = {
        {2,1},{2,-1},{1,2},{1,-2},{-1,2},{-1,-2},{-2,1},{-2,-1}};
    set<pair<int,int>> vis;                    // unordered_set needs a pair hash
    queue<pair<int,int>> q;
    vis.insert({0,0});
    q.push({0,0});
    int moves = 0;
    while (!q.empty()) {
        int sz = q.size();                     // snapshot the level
        while (sz--) {
            auto [cx, cy] = q.front(); q.pop();
            if (cx == x && cy == y) return moves;
            for (auto [dx, dy] : dirs) {
                pair<int,int> nxt = {cx + dx, cy + dy};
                if (vis.insert(nxt).second)    // mark on push
                    q.push(nxt);
            }
        }
        moves++;
    }
    return -1;
}
```

## Session Notes (MAANG rating 3/5)
- Strong: unweighted-shortest-path ⇒ BFS justification stated unprompted; correct code on first paste.
- Weak: assumed grid bounds on an infinite board; added `visited` only after a level-2 trace; V in terms of d wrong (8·d); set-vs-unordered_set mix-up.
- Pattern: same mechanical/verbal follow-through gap as earlier cards (insight right, articulation lags).
