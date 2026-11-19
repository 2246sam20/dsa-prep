# Network Delay Time — Medium
Problem Link: https://leetcode.com/problems/network-delay-time/  (HelloInterview: https://www.hellointerview.com/learn/code/graphs/network-delay-time)
Solved Date: 2026-10-24
Pattern Tag: dijkstra / broadcast-time-max-dist
Time Spent: 34 min — wall-clock approx · target 30 min · ⚠️ over

## SRS Tracking
- Stage: 4
- Review Date: 2026-11-28
- Last Rating: Strong
- Review Count: 2
- Graduated: No

---

# Real World Analogy
An alert is broadcast from one office and forwarded over one-way phone lines, each with its own delay. Everyone gets it by the fastest chain of calls, and the *last* person to hear sets when "everyone knows."

## Recognition
- Recognition cue: "directed edges times[i] = (ui, vi, wi)" and the minimum time for ALL nodes to receive a signal from `k` — weighted edges plus a shortest-time question from one source.
- Confusable with: BFS (not named in the 2026-11-13 review) — BFS finds fewest hops, but edge weights differ, so fewest hops ≠ least time.

## Core Insight
Every server's arrival time is its shortest distance from `k`, and the answer is the max of those distances (or -1 if any server is unreachable).

## Approach
Weights are positive and non-uniform, so BFS is wrong and Dijkstra gives the shortest time to each server. Run it from `k` with a min-heap. The largest finalized distance is the answer, unless some server was never reached.

## Mental Model

╔══════════════════════════════════════════╦══════════════════════════════════════════════════════╗
║ Decision                                 ║ Why                                                  ║
╠══════════════════════════════════════════╬══════════════════════════════════════════════════════╣
║ Dijkstra, not BFS                        ║ Edges have different positive weights; fewest hops   ║
║                                          ║ ≠ least time                                         ║
║ Answer = max of all shortest dists       ║ Last server to hear determines "everyone received"   ║
║ Directed adjacency list (u → v only)     ║ Edge [u,v,w] is one-way; reverse is NOT a link       ║
║ dist[] filled with INT_MAX               ║ Never-relaxed node stays INT_MAX → unreachable → -1  ║
║ Skip if d > dist[curr]                   ║ Lazy deletion: heap holds stale longer-path entries  ║
║ Update max_t AFTER the stale skip        ║ Pops come out in nondecreasing order; stale d would  ║
║                                          ║ inflate the answer                                   ║
╚══════════════════════════════════════════╩══════════════════════════════════════════════════════╝

## Pseudocode
```
build directed adj list: adj[u].push({v, w})
dist[1..n] = INF; dist[k] = 0
min-heap pq = [{0, k}]
max_t = 0
while pq not empty:
  (d, u) = pop
  if d > dist[u]: continue          # stale
  max_t = max(max_t, d)
  for (v, w) in adj[u]:
    if d + w < dist[v]:
      dist[v] = d + w
      push {dist[v], v}
if any dist[i] == INF: return -1
return max_t
```

## Complexity

### Time: O(E log V)

╔═══════════════════════╦════════════════╦══════════════════════════════════════════════╗
║ Component             ║ Cost           ║ Why                                          ║
╠═══════════════════════╬════════════════╬══════════════════════════════════════════════╣
║ Build adjacency list  ║ O(E)           ║ One push per edge                            ║
║ Heap pushes / pops    ║ O(E log V)     ║ ≤ E+1 pushes (a push needs a successful      ║
║                       ║                ║ relax); each costs log E ≤ 2 log V           ║
║ Relax loop            ║ O(E)           ║ Each node's edges scanned once (stale skip)  ║
║ dist init + final scan║ O(V)           ║ No log factor; absorbed                      ║
║ Total                 ║ O(E log V)     ║ (V+E) log V is a valid but looser bound      ║
╚═══════════════════════╩════════════════╩══════════════════════════════════════════════╝

### Space: O(V + E)

╔══════════════════╦══════════╦══════════════════════════════════════════════╗
║ Structure        ║ Size     ║ Why                                          ║
╠══════════════════╬══════════╬══════════════════════════════════════════════╣
║ Adjacency list   ║ O(V + E) ║ V vectors + E entries                        ║
║ Heap             ║ O(E)     ║ Lazy deletion leaves stale duplicates; ≤E+1  ║
║ dist[]           ║ O(V)     ║ One slot per node (absorbed by V in adj)     ║
╚══════════════════╩══════════╩══════════════════════════════════════════════╝

### Why Optimal
Every edge must be inspected to rule out a shorter path, and a heap-based Dijkstra is the standard best for non-negative weights without special structure. Fibonacci heap gives O(E + V log V), impractical.

╔══════════════════════╦══════════════╦════════════════════════════════════════════╗
║ Algorithm / Approach ║ Time         ║ Note                                       ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ This solution        ║ O(E log V)   ║ Binary-heap Dijkstra, lazy deletion        ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ Bellman-Ford         ║ O(V·E)       ║ Simpler, handles negative edges; too slow  ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ Plain BFS            ║ —            ║ WRONG: ignores weights                     ║
╚══════════════════════╩══════════════╩════════════════════════════════════════════╝

## Watch Out For
- Edges are DIRECTED: `[3,2,1]` is 3→2, not 2→3 (example 2 returns -1).
- Nodes are 1-indexed → adj/dist sized n+1, and the unreachable scan runs 1..n (not 0).
- Skip stale pops BEFORE updating `max_t`.
- Unreachable check must come from `dist`, not from `max_t`.
- `n=1`, no edges → 0, not -1. `priority_queue` uses `top()`, not `front()`.
- Don't forget the min-heap comparator: `priority_queue<pii, vector<pii>, greater<pii>>`.

## Dry Run
`n=4, k=1`, edges `[1,2,1] [1,3,4] [2,3,2] [3,4,1]`

```
init   dist=[_,0,∞,∞,∞]  pq=[{0,1}]
pop {0,1}: max_t=0  relax 1→2: dist2=1 push{1,2} · 1→3: dist3=4 push{4,3}   pq=[{1,2},{4,3}]
pop {1,2}: max_t=1  relax 2→3: 1+2=3<4 → dist3=3 push{3,3}                  pq=[{3,3},{4,3}]
pop {3,3}: max_t=3  relax 3→4: dist4=4 push{4,4}                            pq=[{4,3},{4,4}]
pop {4,3}: 4>dist3=3 → stale, skip
pop {4,4}: max_t=4  no outgoing edges
all dist finite → return 4
```

## Boiler Plate Template
Single-source Dijkstra, C++ (adapt: return dist[] for shortest paths, or max for broadcast time).

```cpp
using pii = pair<int,int>;                       // {dist, node}
vector<vector<pii>> adj(n + 1);                  // {nbr, wt}; directed
for (auto& e : edges) adj[e[0]].push_back({e[1], e[2]});

priority_queue<pii, vector<pii>, greater<pii>> pq;
vector<int> dist(n + 1, INT_MAX);
dist[src] = 0;
pq.push({0, src});

while (!pq.empty()) {
    auto [d, u] = pq.top(); pq.pop();
    if (d > dist[u]) continue;                   // stale entry
    for (auto [v, w] : adj[u]) {
        if (d + w < dist[v]) {
            dist[v] = d + w;
            pq.push({dist[v], v});
        }
    }
}
// network delay: max over dist[1..n], -1 if any == INT_MAX
```
