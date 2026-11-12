# Group 4 — Graphs
# Patterns: Build Graph · DFS · BFS · Cycle Detection · Topological Sort · Bipartite · Dijkstra · Union-Find · MST
# Prerequisite: Group 2 (Queue for BFS, Stack for iterative DFS) · Group 3 (DFS recursive)
# Daily read: open this when working on any graph pattern (3 min)

---

## PREREQUISITE CHAIN
```
DFS recursive (Group 3)       Queue / BFS (Group 2)
        │                              │
        ▼                              ▼
  DFS on Graph              BFS on Graph (unweighted shortest path)
        │                              │
        ├──► Cycle detection           ├──► Multi-source BFS
        ├──► Connected components      └──► Bipartite check (2-coloring)
        └──► Topological Sort (DFS)
                                 Topological Sort (Kahn's BFS)
                                       │
                                       └──► Cycle detection in directed graph

Union-Find (standalone)
        │
        ├──► Cycle detection (undirected)
        └──► MST — Kruskal's

BFS + Heap (Group 2 Heap)
        │
        └──► Dijkstra (weighted shortest path)
                │
                └──► MST — Prim's
```

---

## ── BUILD ADJACENCY LIST ────────────────────────────────────────────────────

```java
// Undirected graph
Map<Integer, List<Integer>> graph = new HashMap<>();
for (int[] edge : edges) {
    graph.computeIfAbsent(edge[0], k -> new ArrayList<>()).add(edge[1]);
    graph.computeIfAbsent(edge[1], k -> new ArrayList<>()).add(edge[0]);
}

// Directed graph (one direction only)
graph.computeIfAbsent(edge[0], k -> new ArrayList<>()).add(edge[1]);

// Weighted graph (Dijkstra)
Map<Integer, List<int[]>> graph = new HashMap<>();  // int[] = {neighbor, weight}
graph.computeIfAbsent(u, k -> new ArrayList<>()).add(new int[]{v, weight});
```

⚠️ Watch out: undirected graphs need BOTH directions added. Directed graphs get only one. Forgetting the reverse direction is the most common graph setup bug.

---

## ── DFS ON GRAPH ────────────────────────────────────────────────────────────
# Real world: exploring a cave system — go as deep as possible before backtracking.

```java
void dfs(int node, boolean[] visited, Map<Integer, List<Integer>> graph) {
    visited[node] = true;
    for (int neighbor : graph.getOrDefault(node, new ArrayList<>())) {
        if (!visited[neighbor]) {
            dfs(neighbor, visited, graph);
        }
    }
}

// Count connected components
int components = 0;
for (int i = 0; i < n; i++) {
    if (!visited[i]) { dfs(i, visited, graph); components++; }
}
```

⚠️ Watch out: mark visited BEFORE recursing — not after. Otherwise you'll revisit nodes and potentially hit infinite recursion.

---

## ── CYCLE DETECTION ─────────────────────────────────────────────────────────
# Undirected graph — node visited AND not the parent = cycle
# Directed graph — node in current DFS path (recStack) = cycle

```java
// Undirected — DFS with parent tracking
boolean hasCycle(int node, int parent, boolean[] visited, Map<Integer, List<Integer>> graph) {
    visited[node] = true;
    for (int neighbor : graph.getOrDefault(node, new ArrayList<>())) {
        if (!visited[neighbor]) {
            if (hasCycle(neighbor, node, visited, graph)) return true;
        } else if (neighbor != parent) return true;   // visited AND not parent = cycle
    }
    return false;
}

// Directed — DFS with recursion stack
boolean[] visited, recStack;
boolean hasCycle(int node) {
    visited[node] = true;
    recStack[node] = true;
    for (int neighbor : graph.getOrDefault(node, new ArrayList<>())) {
        if (!visited[neighbor] && hasCycle(neighbor)) return true;
        if (recStack[neighbor]) return true;           // back edge = cycle
    }
    recStack[node] = false;                            // remove from current path
    return false;
}
```

⚠️ Watch out: undirected uses `parent` to avoid false cycles. Directed uses `recStack` — must set it to false on backtrack.

---

## ── TOPOLOGICAL SORT ────────────────────────────────────────────────────────
# Real world: course prerequisites — you must take X before Y before Z.
# Only valid for Directed Acyclic Graphs (DAGs).

```java
// Kahn's Algorithm (BFS — preferred, detects cycle naturally)
int[] inDegree = new int[numCourses];
Map<Integer, List<Integer>> adj = new HashMap<>();

for (int[] pre : prerequisites) {
    int course = pre[0], prereq = pre[1];
    adj.computeIfAbsent(prereq, k -> new ArrayList<>()).add(course);  // prereq → course
    inDegree[course]++;
}

Queue<Integer> queue = new LinkedList<>();
for (int i = 0; i < numCourses; i++) {
    if (inDegree[i] == 0) queue.add(i);
}

int processed = 0;
while (!queue.isEmpty()) {
    int curr = queue.poll();
    processed++;
    for (int next : adj.getOrDefault(curr, Collections.emptyList())) {
        if (--inDegree[next] == 0) queue.add(next);
    }
}

// Cycle check: processed != numCourses → cycle exists (nodes in cycle never reach inDegree 0)
return processed == numCourses;
```

⚠️ Watch out: if `processed < numCourses` after BFS, a cycle exists — nodes in the cycle never reach inDegree 0 so they're never enqueued.

---

## ── BIPARTITE CHECK ─────────────────────────────────────────────────────────
# Real world: split people into two teams so no two teammates dislike each other.
# 2-coloring: if you can color all nodes with 2 colors (no adjacent same color) → bipartite.

```java
int[] color = new int[n];
Arrays.fill(color, -1);

boolean isBipartite(int start) {
    Queue<Integer> queue = new LinkedList<>();
    queue.offer(start);
    color[start] = 0;
    while (!queue.isEmpty()) {
        int node = queue.poll();
        for (int neighbor : graph.get(node)) {
            if (color[neighbor] == -1) {
                color[neighbor] = 1 - color[node];    // flip color
                queue.offer(neighbor);
            } else if (color[neighbor] == color[node]) return false;  // same color = not bipartite
        }
    }
    return true;
}
```

⚠️ Watch out: run bipartite check from EVERY unvisited node — graph may be disconnected.

---

## ── DIJKSTRA — SHORTEST PATH ────────────────────────────────────────────────
# Real world: Google Maps finding the fastest route — always extend the cheapest known path first.
# Prerequisite: BFS (Group 2) + Heap (Group 2) — Dijkstra IS a BFS with a priority queue.

```java
int[] dist = new int[n];
Arrays.fill(dist, Integer.MAX_VALUE);
dist[src] = 0;

PriorityQueue<int[]> pq = new PriorityQueue<>((a, b) -> a[0] - b[0]); // {cost, node}
pq.offer(new int[]{0, src});

while (!pq.isEmpty()) {
    int[] curr = pq.poll();
    int cost = curr[0], node = curr[1];

    if (cost > dist[node]) continue;                   // stale entry — skip

    for (int[] neighbor : graph.getOrDefault(node, new ArrayList<>())) {
        int nextNode = neighbor[0], weight = neighbor[1];
        int newCost = dist[node] + weight;
        if (newCost < dist[nextNode]) {
            dist[nextNode] = newCost;
            pq.offer(new int[]{newCost, nextNode});
        }
    }
}
```

⚠️ Watch out: `if (cost > dist[node]) continue` — the heap may have stale entries from before we found a shorter path. This single line prevents reprocessing them. Without it, Dijkstra is wrong.

### Variant — Hop-Limited Shortest Path (at most K stops → BFS by levels)
# Use when: path length is capped (e.g. Cheapest Flights Within K Stops). k stops = k+1 edges.
# Plain Dijkstra FAILS: a cheap many-stop path settles a node first and prunes the pricier
# FEWER-stop path that may be the only legal one. Explore in edge-count order instead.
# Card: cheapest-flights-within-k-stops-solved.md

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

⚠️ Watch out — the OPPOSITE of standard Dijkstra:
- NO `if (d > dist[u]) continue` on pop — a costlier entry may have fewer stops.
- Entry carries its OWN cost `d`; never read `dist[u]` on pop (it may come from a longer path).
- Don't return on first pop of `dst` — FIFO pops by stops, not price. Drain, then read `dist[dst]`.
- Plain FIFO queue suffices: every push = stops + 1 → level order. Time O(k·E), not O(V+E).

### Variant — Bottleneck Path (cost = MAX edge on path, not SUM)
# Use when: path cost is its single worst step (e.g. Path With Minimum Effort, grid heights).
# Dijkstra still works: max(d, w) never decreases along a path, so "first pop is final" holds.
# One-line change from standard: `d + w` → `max(d, w)`. Implicit grid graph, no adj list.
# Card: path-with-minimum-effort-solved.md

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

⚠️ Watch out:
- Cost is `max(d, edge)`, NOT `d + edge`.
- Build `nd` from the POPPED `d`, not from `effort[x][y]`.
- Stale-pop skip is back (unlike hop-limited) — optional for correctness, saves rework.
- Time O(nm log nm): pushes ≤ edges ≈ 4nm; each costs log(nm). Equivalent to O(E log V).
- Alternatives: binary search on effort + BFS, or Union-Find over edges sorted by weight.

---

## ── UNION-FIND ──────────────────────────────────────────────────────────────
# Real world: friend groups — find which group someone belongs to, merge groups together.
# Use when: dynamic connectivity, cycle detection, MST (Kruskal).

```java
int[] parent, rank;

void init(int n) {
    parent = new int[n];
    rank = new int[n];
    for (int i = 0; i < n; i++) parent[i] = i;
}

int find(int x) {
    if (parent[x] != x) parent[x] = find(parent[x]);  // path compression
    return parent[x];
}

boolean union(int x, int y) {
    int px = find(x), py = find(y);
    if (px == py) return false;                         // already connected = cycle
    if (rank[px] < rank[py]) { int tmp = px; px = py; py = tmp; }
    parent[py] = px;                                    // union by rank
    if (rank[px] == rank[py]) rank[px]++;
    return true;
}
```

⚠️ Watch out: `union()` returning `false` = they were already connected = adding this edge creates a cycle. This is the key signal for Redundant Connection problems.

---

## ── MST — KRUSKAL'S (Union-Find) ───────────────────────────────────────────
# Real world: connecting cities with minimum total road cost — always pick cheapest safe road.
# Prerequisite: Union-Find (above)

```java
// Sort all edges by weight, greedily pick if it doesn't form a cycle
Arrays.sort(edges, (a, b) -> a[2] - b[2]);   // edges = {u, v, weight}
init(n);
int totalCost = 0, edgesUsed = 0;

for (int[] edge : edges) {
    if (union(edge[0], edge[1])) {            // false = would form cycle, skip
        totalCost += edge[2];
        if (++edgesUsed == n - 1) break;      // MST complete (n-1 edges)
    }
}
```

---

## ── MST — PRIM'S (Min-Heap) ────────────────────────────────────────────────
# Real world: growing a tree from one city, always connecting the nearest unvisited city.
# Prerequisite: Dijkstra pattern — same heap structure.
# Best for dense graphs (many edges) like Min Cost to Connect All Points.

```java
boolean[] inMST = new boolean[n];
PriorityQueue<int[]> pq = new PriorityQueue<>((a, b) -> a[0] - b[0]); // {cost, node}
pq.offer(new int[]{0, 0});   // start from node 0
int totalCost = 0, nodesAdded = 0;

while (!pq.isEmpty() && nodesAdded < n) {
    int[] curr = pq.poll();
    int cost = curr[0], node = curr[1];
    if (inMST[node]) continue;              // already in MST — skip
    inMST[node] = true;
    totalCost += cost;
    nodesAdded++;
    for (int[] neighbor : graph.getOrDefault(node, new ArrayList<>())) {
        if (!inMST[neighbor[0]]) pq.offer(new int[]{neighbor[1], neighbor[0]});
    }
}
```

⚠️ Watch out: `if (inMST[node]) continue` — same stale entry guard as Dijkstra. Without it you'll add nodes to MST multiple times.

### Variant — Implicit Graph (no adjacency list, compute distances on the fly)
# Use when: every point connects to every other point (e.g. Min Cost to Connect All Points)
# node index → look up coordinates via points[node][0], points[node][1]

```java
PriorityQueue<PointCost> minHeap = new PriorityQueue<>(Comparator.comparingInt(a -> a.cost));
minHeap.offer(new PointCost(0, 0));
Set<Integer> visited = new HashSet<>();
int total = 0, connected = 0;

while (!minHeap.isEmpty()) {
    var curr = minHeap.poll();
    if (visited.contains(curr.node)) continue;
    visited.add(curr.node);
    total += curr.cost;
    connected++;
    for (int j = 0; j < n; j++) {
        if (!visited.contains(j)) {
            int dist = Math.abs(points[curr.node][0] - points[j][0])
                     + Math.abs(points[curr.node][1] - points[j][1]);
            minHeap.offer(new PointCost(j, dist));
        }
    }
}
return connected == n ? total : -1;

record PointCost(int node, int cost) {}
```

⚠️ `curr.node` is an index — never use it as a coordinate. Always do `points[node][0]` / `points[node][1]`.
⚠️ Visited check inside inner loop is on `j` (the neighbor), not `node` (already visited).
⚠️ Manhattan distance needs two separate `Math.abs()` calls — one wrapping `dx + dy` is wrong.
⚠️ Space is O(n²) — heap accumulates up to n² entries across all pushes.

### Variant — Virtual Node (well + pipe problems)
# Use when: some nodes can self-source (e.g. build a well) AND connect via edges (pipes).
# Trick: add virtual node 0 → every real node with cost = self-source cost. Run Prim's from 0.

```java
// add virtual node 0 connected to each house via well cost
for (int i = 1; i <= n; i++) {
    graph.computeIfAbsent(0, k -> new ArrayList<>()).add(new int[]{i, wells[i - 1]});
    graph.computeIfAbsent(i, k -> new ArrayList<>()).add(new int[]{0, wells[i - 1]});
}
// add pipes normally, then run Prim's from node 0 with cost 0
minHeap.offer(new int[]{0, 0});
```

⚠️ wells[] is 0-indexed, houses are 1-indexed — always use wells[i-1].
⚠️ No connected check needed — virtual node 0 guarantees every house is reachable by construction.

### When to use `connected == n` check in Prim's

╔══════════════════════════════════════════╦════════════════════════════════════════════════════╗
║ Situation                                ║ Connected check?                                   ║
╠══════════════════════════════════════════╬════════════════════════════════════════════════════╣
║ Virtual node added (universal connector) ║ Drop it — always connected by construction         ║
║ All-pairs edges computed (implicit graph)║ Drop it — every node reachable                     ║
║ Problem says "guaranteed connected"      ║ Drop it — trust the constraint                     ║
║ Raw edges only, no synthetic edges       ║ Keep it — graph may be disconnected                ║
║ Problem says "return -1 if impossible"   ║ Keep it — that IS the impossible case              ║
╚══════════════════════════════════════════╩════════════════════════════════════════════════════╝
