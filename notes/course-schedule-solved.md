# Course Schedule — Medium
Problem Link: https://leetcode.com/problems/course-schedule/
Solved Date: 2026-10-18
Pattern Tag: graph-bfs / topological-sort-kahn
Time Spent: 16 min — wall-clock approx · target 30 min · ✅ under

## SRS Tracking
- Stage: 4
- Review Date: 2026-12-09
- Last Rating: Strong
- Review Count: 3
- Graduated: No

---

# Real World Analogy
Getting dressed: socks before shoes, shirt before jacket. If two items each demand the other first (shoes need socks, socks need shoes), you can never finish dressing. Keep picking anything with no unmet requirement; if you get stuck with items left over, there is a loop.

## Core Insight
Courses are nodes and `b → a` edges are prerequisites. A valid schedule is a topological order, and one exists iff the graph has no cycle. Kahn's algorithm detects this for free: nodes on a cycle never reach indegree 0, so they never enter the order.

## Approach
Build a directed adjacency list (`prereq → course`) and an indegree count per course. Queue every course with indegree 0. Pop one, add it to the order, and decrement the indegree of its dependents, queueing any that hit 0. At the end, return whether the order contains all `numCourses` courses.

## Mental Model

╔══════════════════════════════════════════╦══════════════════════════════════════════════════════╗
║ Decision                                 ║ Why                                                  ║
╠══════════════════════════════════════════╬══════════════════════════════════════════════════════╣
║ Edge direction `prereq → course`         ║ `[a,b]` means b before a, so edge goes b → a;        ║
║                                          ║ indegree[a]++ counts unmet prerequisites of a        ║
╠══════════════════════════════════════════╬══════════════════════════════════════════════════════╣
║ Seed queue with all indegree-0 nodes     ║ Courses with no prerequisites can be taken now;      ║
║                                          ║ there may be several start points                    ║
╠══════════════════════════════════════════╬══════════════════════════════════════════════════════╣
║ Decrement dependents on pop              ║ Finishing a course satisfies one prerequisite of     ║
║                                          ║ each dependent; at 0 they are unlocked               ║
╠══════════════════════════════════════════╬══════════════════════════════════════════════════════╣
║ Compare order size to numCourses         ║ A cycle's nodes never reach indegree 0, so they are  ║
║                                          ║ never processed; size < V means a cycle              ║
╚══════════════════════════════════════════╩══════════════════════════════════════════════════════╝

## Pseudocode
```
adj[V], indegree[V] = 0
for [a, b] in prerequisites
  adj[b].push(a)
  indegree[a]++
queue = all i with indegree[i] == 0
order = []
while queue not empty
  cur = pop front
  order.push(cur)
  for nbr in adj[cur]
    indegree[nbr]--
    if indegree[nbr] == 0 -> push nbr
return order.size == numCourses
```

## Complexity

### Time: O(V + E)

╔═══════════════════════╦════════════════╦══════════════════════════════════════════════╗
║ Component             ║ Cost           ║ Why                                          ║
╠═══════════════════════╬════════════════╬══════════════════════════════════════════════╣
║ Build adj + indegree  ║ O(E)           ║ One pass over prerequisites                  ║
║ Seed queue            ║ O(V)           ║ Scan all indegrees once                      ║
║ Kahn loop             ║ O(V + E)       ║ Each node queued once, each edge relaxed once║
║ Total                 ║ O(V + E)       ║                                              ║
╚═══════════════════════╩════════════════╩══════════════════════════════════════════════╝

### Space: O(V + E)

╔══════════════════╦══════════╦══════════════════════════════════════════════╗
║ Structure        ║ Size     ║ Why                                          ║
╠══════════════════╬══════════╬══════════════════════════════════════════════╣
║ Adjacency list   ║ O(V + E) ║ V list headers + exactly E entries (one push ║
║                  ║          ║ per prerequisite). NOT O(V): a DAG can have  ║
║                  ║          ║ up to ~V²/2 edges                            ║
║ indegree         ║ O(V)     ║ One counter per course                       ║
║ queue            ║ O(V)     ║ Each node enters at most once                ║
║ order            ║ O(V)     ║ Could be replaced by a counter               ║
╚══════════════════╩══════════╩══════════════════════════════════════════════╝

### Why Optimal
Every course and every prerequisite must be inspected at least once to rule out a cycle, so O(V + E) is a lower bound.

╔══════════════════════╦══════════════╦════════════════════════════════════════════╗
║ Algorithm / Approach ║ Time         ║ Note                                       ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ This solution (Kahn) ║ O(V + E)     ║ BFS on indegrees; cycle = order too short  ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ DFS 3-color          ║ O(V + E)     ║ Cycle if a GRAY node is revisited; uses    ║
║                      ║              ║ recursion stack O(V)                       ║
╚══════════════════════╩══════════════╩════════════════════════════════════════════╝

## Watch Out For
- Edge direction: `[a,b]` is `b → a`. Reversing it still gives a correct bool here but breaks Course Schedule II (the actual order).
- Space of the adjacency list is O(V + E), not O(V). Stated wrong in this session.
- After popping the seed node the queue holds only newly unlocked nodes. Mistraced as `[0]` instead of `[4]` in the dry run.
- `vector<int> adj[numCourses]` is a variable-length array (GCC extension, not standard C++). Use `vector<vector<int>> adj(numCourses)`.
- `order.size() == numCourses` compares unsigned with signed; cast or use a `processed` counter.
- Courses with no prerequisites and no dependents are isolated nodes; they get indegree 0 and are processed normally.
- Self-prerequisite `[0,0]` gives indegree[0] = 1 and never unlocks, so it correctly returns false.

## Dry Run
`numCourses = 5, prerequisites = [[1,0],[2,1],[3,2],[1,3],[4,0]]`
- adj: 0:[1,4] · 1:[2] · 2:[3] · 3:[1] · 4:[]
- indegree: [0, 2, 1, 1, 1] → queue = [0], order = []
- pop 0 → order [0]; indegree[1] = 1, indegree[4] = 0 → queue [4]
- pop 4 → order [0, 4]; no neighbors → queue empty
- order.size = 2 ≠ 5 → false (cycle 1→2→3→1 never reached indegree 0)

## Boiler Plate Template
```cpp
// Kahn's algorithm: returns true if all courses can be ordered (no cycle)
bool canFinish(int numCourses, vector<vector<int>>& prerequisites) {
    vector<vector<int>> adj(numCourses);
    vector<int> indegree(numCourses, 0);
    for (auto& p : prerequisites) {
        adj[p[1]].push_back(p[0]);   // prereq -> course
        indegree[p[0]]++;
    }
    queue<int> q;
    for (int i = 0; i < numCourses; i++)
        if (indegree[i] == 0) q.push(i);

    int processed = 0;               // or collect `order` for Course Schedule II
    while (!q.empty()) {
        int cur = q.front(); q.pop();
        processed++;
        for (int nbr : adj[cur])
            if (--indegree[nbr] == 0) q.push(nbr);
    }
    return processed == numCourses;  // < V means a cycle exists
}
```
