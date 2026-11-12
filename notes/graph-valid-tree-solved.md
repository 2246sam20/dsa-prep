# Graph Valid Tree — Medium
Problem Link: https://leetcode.com/problems/graph-valid-tree/ (HelloInterview: https://www.hellointerview.com/learn/code/depth-first-search/graph-valid-tree)
Solved Date: 2026-10-15
Pattern Tag: graph-dfs / cycle-undirected
Time Spent: 52 min — wall-clock approx · target 30 min · ⚠️ over

## SRS Tracking
- Stage: 4
- Review Date: 2026-11-25
- Last Rating: Strong
- Review Count: 3
- Graduated: No

---

# Real World Analogy
A company org chart: a valid one has exactly one boss chain with nobody reporting in a loop (no cycle), and everyone connects to the same CEO (one component). Two departments with no link, or two managers reporting to each other's reports, both break it.

## Core Insight
A valid tree = NO cycle AND exactly ONE connected component. Cycle check alone misses a disconnected forest; component count alone misses a cycle.

## Approach
Build an undirected adjacency list. Loop over all nodes; each unvisited node starts a new component (count it) and runs a DFS carrying its parent. In the DFS, a visited neighbor that is not the parent means a cycle. Return false on any cycle or if more than one component starts.

## Mental Model

╔══════════════════════════════════════════╦══════════════════════════════════════════════════════╗
║ Decision                                 ║ Why                                                  ║
╠══════════════════════════════════════════╬══════════════════════════════════════════════════════╣
║ Pass `parent` into the DFS               ║ Undirected edge u-v is stored both ways; seeing the  ║
║                                          ║ parent again is the edge we came by, not a cycle     ║
╠══════════════════════════════════════════╬══════════════════════════════════════════════════════╣
║ Outer loop over all n nodes              ║ Graph may be disconnected; starting only from 0      ║
║                                          ║ would never see other components                     ║
╠══════════════════════════════════════════╬══════════════════════════════════════════════════════╣
║ Count components, bail at > 1            ║ Tree = connected, so a 2nd DFS start means false     ║
╚══════════════════════════════════════════╩══════════════════════════════════════════════════════╝

## Pseudocode
```
build adj list (both directions)
vis[n] = false, comps = 0
for i in 0..n-1
  if !vis[i]
    comps++
    if dfs(i, -1) finds cycle -> return false
  if comps > 1 -> return false
return true

dfs(node, parent)
  vis[node] = true
  for nbr in adj[node]
    if !vis[nbr]
      if dfs(nbr, node) -> return true
    else if nbr != parent -> return true   // cycle
  return false
```

## Complexity

### Time: O(V + E)

╔═══════════════════════╦════════════════╦══════════════════════════════════════════════╗
║ Component             ║ Cost           ║ Why                                          ║
╠═══════════════════════╬════════════════╬══════════════════════════════════════════════╣
║ Build adjacency list  ║ O(E)           ║ One pass over edges, 2 pushes each           ║
║ DFS over all nodes    ║ O(V + E)       ║ Each node visited once, each adj entry (2E)  ║
║                       ║                ║ scanned once                                 ║
║ Total                 ║ O(V + E)       ║ Constant 2 in 2E drops out                   ║
╚═══════════════════════╩════════════════╩══════════════════════════════════════════════╝

### Space: O(V + E)

╔══════════════════╦══════════╦══════════════════════════════════════════════╗
║ Structure        ║ Size     ║ Why                                          ║
╠══════════════════╬══════════╬══════════════════════════════════════════════╣
║ Adjacency list   ║ O(V + E) ║ V vectors, 2E entries                        ║
║ vis array        ║ O(V)     ║ One flag per node                            ║
║ Recursion stack  ║ O(V)     ║ Worst case a path graph; absorbed by total   ║
╚══════════════════╩══════════╩══════════════════════════════════════════════╝

### Why Optimal
Every edge and node must be inspected at least once to certify a tree, so O(V + E) is a lower bound.

╔══════════════════════╦══════════════╦════════════════════════════════════════════╗
║ Algorithm / Approach ║ Time         ║ Note                                       ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ This solution (DFS)  ║ O(V + E)     ║ Cycle + component count                    ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ Edge-count shortcut  ║ O(V + E)     ║ E == n-1 plus one-component check          ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ Union-Find           ║ O(E·α(V))    ║ Cycle if endpoints share a root; E == n-1  ║
╚══════════════════════╩══════════════╩════════════════════════════════════════════╝

## Watch Out For
- Cycle check alone is NOT enough: `n=4, [[0,1],[2,3]]` has no cycle but is disconnected (the user's first stated plan covered only the cycle half; connectivity was added in code).
- Parent check by node id assumes no duplicate edges (guaranteed here); with parallel edges you would need to skip the edge id instead.
- Empty graph (`n=0`) and single node (`n=1, edges=[]`): the code returns true; confirm with the interviewer whether n=0 counts.
- Recursion depth is O(V); for very large V a path graph risks stack overflow, so consider iterative DFS or Union-Find.
- Debrief (constraints / edge cases) was skipped this session by choice; only "empty graph" was named. Also untested: self-loop `[0,0]` (caught as a cycle since `vis[0] && 0 != parent`), out-of-range labels.

## Dry Run
`n=5, edges=[[0,1],[1,2],[2,3],[1,3],[1,4]]`
- adj: 0:[1] · 1:[0,2,3,4] · 2:[1,3] · 3:[2,1] · 4:[1]
- i=0: comps=1, dfs(0,-1) → dfs(1,0) → skip 0 (parent) → dfs(2,1) → skip 1 → dfs(3,2) → skip 2, nbr 1 visited and != parent 2 → cycle → return false.

`n=4, edges=[[0,1],[2,3]]`
- i=0: comps=1, dfs(0) visits 0,1, no cycle. i=1: visited. i=2: unvisited → comps=2 → `comps > 1` → false.

## Boiler Plate Template
```cpp
bool graph_valid_tree(int n, vector<vector<int>>& edges) {
    vector<vector<int>> adj(n);
    vector<bool> vis(n, false);
    for (auto& e : edges) {
        adj[e[0]].push_back(e[1]);
        adj[e[1]].push_back(e[0]);
    }
    // returns true if a cycle is found
    function<bool(int,int)> dfs = [&](int curr, int parent) {
        vis[curr] = true;
        for (int nbr : adj[curr]) {
            if (!vis[nbr]) {
                if (dfs(nbr, curr)) return true;
            } else if (nbr != parent) return true;
        }
        return false;
    };
    int comps = 0;
    for (int i = 0; i < n; i++) {
        if (!vis[i]) {
            comps++;
            if (dfs(i, -1)) return false;
        }
        if (comps > 1) return false;
    }
    return true;
}
```
