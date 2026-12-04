# Cheapest Flights Within K Stops — Medium
Problem Link: https://leetcode.com/problems/cheapest-flights-within-k-stops/  (HelloInterview: https://www.hellointerview.com/learn/code/graphs/cheapest-flights-k-stops)
Solved Date: 2026-10-27
Pattern Tag: dijkstra / k-stops-bfs-levels
Time Spent: 62 min — wall-clock approx · target 30 min · ⚠️ over

## SRS Tracking
- Stage: 3
- Review Date: 2026-12-09
- Last Rating: Strong
- Review Count: 5
- Graduated: No

---

# Real World Analogy
Booking a trip where you'll accept at most k layovers. The cheapest itinerary overall may have too many layovers, so you compare fares level by level: every 1-layover option, then every 2-layover option, and so on, never going past the layover cap.

## Core Insight
With a hop limit, "cheapest so far" is not enough to settle a node. A pricier path with **fewer stops** may be the only one that fits, so the stop count must travel with the cost, and we explore in **stop order** instead of price order.

## Approach
BFS level by level, where the level is the number of flights taken. Each queue entry carries its own `{stops, cost, city}`. When expanding, push a neighbor only if this cost beats the best cost seen for it, and never expand entries that already used `k+1` flights. Drain the whole queue; the answer is `dist[dst]`, or -1.

## Mental Model

╔══════════════════════════════════════════╦══════════════════════════════════════════════════════╗
║ Decision                                 ║ Why                                                  ║
╠══════════════════════════════════════════╬══════════════════════════════════════════════════════╣
║ NOT plain Dijkstra (price-keyed heap)    ║ Cheap many-stop path settles a node first; the       ║
║                                          ║ costlier FEWER-stop path (maybe the only legal one)  ║
║                                          ║ gets pruned                                          ║
║ Order by stops → plain FIFO queue        ║ Every push = popped stops + 1, so queue holds only   ║
║                                          ║ levels s and s+1 → BFS order; heap adds nothing      ║
║ Entry carries its OWN cost d             ║ dist[u] may since be lowered by a path with more     ║
║                                          ║ stops; using it would undercount stops               ║
║ k stops = k+1 flights (edges)            ║ Stops are intermediate cities; skip expanding when   ║
║                                          ║ stops == k+1                                         ║
║ Prune on PUSH: new_d < dist[nbr]         ║ Whoever set dist[nbr] earlier had ≤ stops AND ≤ cost ║
║                                          ║ → new path is dominated                              ║
║ NO stale skip on POP                     ║ A d > dist[u] entry may have fewer stops — expand it ║
║ Don't return on first pop of dst         ║ First dst pop = fewest stops, not cheapest; drain    ║
║                                          ║ queue, then read dist[dst]                           ║
╚══════════════════════════════════════════╩══════════════════════════════════════════════════════╝

## Pseudocode
```
build directed adj: adj[u].push({v, w})
dist[*] = INF; dist[src] = 0
queue q = [{0, 0, src}]              # {flights used, cost, city}
while q not empty:
  (stops, d, u) = pop front
  if stops == k+1: continue          # no more flights allowed
  for (v, w) in adj[u]:
    if d + w < dist[v]:
      dist[v] = d + w
      push {stops+1, d+w, v}
return dist[dst] == INF ? -1 : dist[dst]
```

## Complexity

### Time: O(k · E)

╔═══════════════════════╦════════════════╦══════════════════════════════════════════════╗
║ Component             ║ Cost           ║ Why                                          ║
╠═══════════════════════╬════════════════╬══════════════════════════════════════════════╣
║ Build adjacency list  ║ O(V + E)       ║ One push per flight                          ║
║ BFS levels            ║ k + 1          ║ Level = flights used, capped at k+1          ║
║ Relaxations per level ║ O(E)           ║ A node can be re-pushed in every level where ║
║                       ║                ║ its cost improves; each edge scanned ≤ once  ║
║                       ║                ║ per level                                    ║
║ Total                 ║ O(k · E)       ║ Same bound as Bellman-Ford with k+1 rounds   ║
╚═══════════════════════╩════════════════╩══════════════════════════════════════════════╝

### Space: O(V + E)

╔══════════════════╦══════════╦══════════════════════════════════════════════╗
║ Structure        ║ Size     ║ Why                                          ║
╠══════════════════╬══════════╬══════════════════════════════════════════════╣
║ Adjacency list   ║ O(V + E) ║ V vectors + E entries                        ║
║ Queue            ║ O(E)     ║ Holds ≤ 2 levels; each level ≤ ~E pushes     ║
║ dist[]           ║ O(V)     ║ One slot per city                            ║
╚══════════════════╩══════════╩══════════════════════════════════════════════╝

### Why Optimal
Any correct answer must consider paths of every length up to k+1, so a k-round relaxation over all edges (O(k·E)) is the standard bound. A stops-aware Dijkstra on `(node, stops)` states is O(kE log(kV)) — not better in the worst case.

╔══════════════════════╦══════════════════╦════════════════════════════════════════════╗
║ Algorithm / Approach ║ Time             ║ Note                                       ║
╠══════════════════════╬══════════════════╬════════════════════════════════════════════╣
║ This solution        ║ O(k · E)         ║ BFS by levels + dist pruning               ║
╠══════════════════════╬══════════════════╬════════════════════════════════════════════╣
║ Bellman-Ford k+1     ║ O(k · E)         ║ Relax all edges from a COPY of dist each   ║
║ rounds               ║                  ║ round (copy prevents same-round chaining)  ║
╠══════════════════════╬══════════════════╬════════════════════════════════════════════╣
║ Dijkstra on          ║ O(kE log(kV))    ║ State = (node, stops); correct but heavier ║
║ (node, stops)        ║                  ║                                            ║
╠══════════════════════╬══════════════════╬════════════════════════════════════════════╣
║ Plain Dijkstra       ║ —                ║ WRONG: prunes fewer-stop pricier paths     ║
╚══════════════════════╩══════════════════╩════════════════════════════════════════════╝

## Watch Out For
- The entry MUST carry its own cost — `{stops, city}` alone silently uses a dist[] value from a longer path.
- Do NOT add Dijkstra's `if (d > dist[u]) continue;` — it kills the fewer-stop path (pop 3 below).
- Do NOT return on the first pop of `dst` — FIFO pops by stops, not by price (trap case below).
- `k` stops = `k+1` flights. Off-by-one here gives the wrong answer on the example.
- Flights are DIRECTED. Return -1 if `dist[dst]` is still INF.
- Time is O(k·E), not O(V+E) — nodes are re-pushed across levels.
- Review 2026-12-04: wrote the (city, stops)-state Dijkstra instead (correct; early return on first dst pop is safe there because the heap is price-ordered). Its cost: states = n·(k+2), state-edges = E·(k+1) — scale EDGES by k too, not just vertices → O(k(n+E) log(nk)) time, O(kE) heap.

## Dry Run
`n=4, src=0, dst=3, k=1` · flights `0→1(1), 0→2(5), 1→2(1), 2→3(1)`

```
init   dist=[0,∞,∞,∞]  q=[{0,0,0}]
pop {0,0,0}: 0→1: 1<∞ push{1,1,1} · 0→2: 5<∞ push{1,5,2}      dist=[0,1,5,∞]
pop {1,1,1}: 1→2: 2<5 push{2,2,2}                              dist=[0,1,2,∞]
pop {1,5,2}: d=5 > dist2=2 but FEWER stops → expand
             2→3: 6<∞ push{2,6,3}                              dist=[0,1,2,6]
pop {2,2,2}: stops == k+1 → skip (0→1→2→3 = 3 needs 2 stops)
pop {2,6,3}: stops == k+1 → skip
queue empty → return dist[3] = 6
```

Trap case (why not return on first dst pop): `k=1`, `0→3(100), 0→1(1), 1→3(1)`

```
pop {0,0,0}: push{1,100,3}, push{1,1,1}
pop {1,100,3}: city == dst → early return 100 ❌   (correct: 0→1→3 = 2)
```

## Boiler Plate Template
Hop-limited shortest path (at most K edges), C++. Use whenever the path length is capped.

```cpp
vector<vector<pair<int,int>>> adj(n);            // {nbr, wt}; directed
for (auto& f : flights) adj[f[0]].push_back({f[1], f[2]});

vector<int> dist(n, INT_MAX);
dist[src] = 0;
queue<tuple<int,int,int>> q;                     // {edges used, cost, node}
q.push({0, 0, src});

while (!q.empty()) {
    auto [steps, d, u] = q.front(); q.pop();
    if (steps == maxEdges) continue;             // maxEdges = k + 1
    for (auto [v, w] : adj[u]) {
        if (d + w < dist[v]) {                   // prune on push only
            dist[v] = d + w;
            q.push({steps + 1, d + w, v});
        }
    }
}
return dist[dst] == INT_MAX ? -1 : dist[dst];    // drain queue first
```
