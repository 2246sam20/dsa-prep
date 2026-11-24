# Maximum Width of Binary Tree — Medium
Problem Link: https://leetcode.com/problems/maximum-width-of-binary-tree/ (HelloInterview: https://www.hellointerview.com/learn/code/breadth-first-search/maximum-width-of-binary-tree)
Solved Date: 2026-10-16
Pattern Tag: bfs / level-order-index
Time Spent: 47 min — wall-clock approx · target 30 min · ⚠️ over (includes ~15 min of unrelated coach-config discussion)

## SRS Tracking
- Stage: 5
- Review Date: 2026-12-26
- Last Rating: Strong
- Review Count: 3
- Graduated: No

---

# Real World Analogy
A theater whose seats are numbered as if every row were completely full. A row's width runs from the first occupied seat to the last occupied seat, and the empty seats in between still count.

## Core Insight
Number every node by its position in a *complete* binary tree (children of `p` are `2p+1`, `2p+2`); a level's width is `last position − first position + 1`, so nulls never need to be stored.

## Approach
Level-order BFS where each queue entry carries its position. At each level the first and last queue entries are the leftmost and rightmost nodes, so the width is one subtraction. Re-base positions to the level's first position before computing children so numbers stay small.

## Mental Model

╔══════════════════════════════════════════╦══════════════════════════════════════════════════════╗
║ Decision                                 ║ Why                                                  ║
╠══════════════════════════════════════════╬══════════════════════════════════════════════════════╣
║ BFS by level (snapshot q.size())         ║ Width is a per-level quantity                        ║
║ Store (node, position) in the queue      ║ Nulls are never enqueued; position encodes the gap   ║
║ child = 2p+1 / 2p+2                      ║ Heap indexing of a complete tree, root = 0           ║
║ width = last − first + 1                 ║ Inclusive count of slots, nulls in between included  ║
║ Re-base: p = pos − first                 ║ Position doubles per level → 2^depth overflows int   ║
║ Use long long for positions              ║ Re-based values can still reach ~2^31 on valid input ║
╚══════════════════════════════════════════╩══════════════════════════════════════════════════════╝

## Pseudocode
```
if root null → 0
queue ← [(root, 0)];  best ← 0
while queue not empty
  sz ← size;  first ← front.pos;  last ← first
  repeat sz times
    (node, pos) ← pop
    last ← pos
    p ← pos − first                       // re-base
    if node.left  → push (left,  2p+1)
    if node.right → push (right, 2p+2)
  best ← max(best, last − first + 1)
return best
```

## Complexity

### Time: O(N)

╔═══════════════════════╦════════════════╦══════════════════════════════════════════════╗
║ Component             ║ Cost           ║ Why                                          ║
╠═══════════════════════╬════════════════╬══════════════════════════════════════════════╣
║ Enqueue + dequeue     ║ O(N)           ║ Each node enters and leaves the queue once   ║
║ Per-level width math  ║ O(H)           ║ One subtraction per level                    ║
║ Total                 ║ O(N)           ║                                              ║
╚═══════════════════════╩════════════════╩══════════════════════════════════════════════╝

### Space: O(N)

╔══════════════════╦══════════╦══════════════════════════════════════════════╗
║ Structure        ║ Size     ║ Why                                          ║
╠══════════════════╬══════════╬══════════════════════════════════════════════╣
║ Queue            ║ O(N)     ║ Widest level; complete tree last level ≈ N/2 ║
╚══════════════════╩══════════╩══════════════════════════════════════════════╝

### Why Optimal
Every node must be inspected at least once, so Ω(N).

╔══════════════════════╦══════════════╦════════════════════════════════════════════╗
║ Algorithm / Approach ║ Time         ║ Note                                       ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ This solution (BFS)  ║ O(N)         ║ Position per node in the queue             ║
║ DFS with first-seen  ║ O(N)         ║ Map depth → first position; same idea,     ║
║ position per depth   ║              ║ O(H) space instead of O(W)                 ║
╚══════════════════════╩══════════════╩════════════════════════════════════════════╝

## Watch Out For
- **Position overflow (the real trap).** Positions grow like 2^depth: a skewed tree of ~32 nodes overflows `int` (UB). Re-base per level AND use `long long` — re-basing alone still overflowed (UBSan) on a valid tree with a 2^30-wide level plus children under its rightmost node. Problem guarantees only the *answer* fits in 32 bits, not the raw positions.
- `long` is 32-bit on Windows; write `long long` (or `unsigned long long`).
- Don't use `0` as a "not set yet" sentinel for `first` — position 0 is valid. Read `q.front().second` before the loop instead.
- Width counts nulls between the ends: it is `last − first + 1`, not the node count.
- Compute `last − first` from the same (un-re-based) values; re-base only when computing children.

## Dry Run
Input `[4, 2, 7, 1]`, answer 2.
- L0: q=[(4,0)] → first=0, last=0 → w=1; push (2,1), (7,2)
- L1: q=[(2,1),(7,2)] → first=1, last=2 → w=2; node 2: p=1−1=0 → push (1, 2·0+1=1); node 7 has no children
- L2: q=[(1,1)] → first=last=1 → w=1
- best = max(1,2,1) = 2 ✅

Edge input that broke the first version: a 40-deep left-skewed chain → expected 1 (raw positions hit 2^40 without re-basing).

## Boiler Plate Template
Reuse for: any "per-level span / gap-aware" tree BFS (width, complete-tree checks, positional views).

```cpp
int maxWidth(TreeNode* root) {
    if (!root) return 0;
    queue<pair<TreeNode*, long long>> q;
    q.push({root, 0});
    long long best = 0;
    while (!q.empty()) {
        int sz = q.size();                       // snapshot the level
        long long first = q.front().second, last = first;
        for (int i = 0; i < sz; i++) {
            auto [node, pos] = q.front(); q.pop();
            last = pos;
            long long p = pos - first;           // re-base: keep numbers small
            if (node->left)  q.push({node->left,  2 * p + 1});
            if (node->right) q.push({node->right, 2 * p + 2});
        }
        best = max(best, last - first + 1);
    }
    return (int)best;
}
```
