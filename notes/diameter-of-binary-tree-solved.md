
# Diameter of Binary Tree — Easy
Problem Link: https://leetcode.com/problems/diameter-of-binary-tree/ (HelloInterview: https://www.hellointerview.com/learn/code/depth-first-search/diameter-of-a-binary-tree)
Solved Date: 2026-10-14
Pattern Tag: tree-dfs / post-order-global
Time Spent: 20 min — self-reported, debrief excluded (wall-clock 28 incl. debrief) · target 15 min · ⚠️ over

## SRS Tracking
- Stage: 4
- Review Date: 2026-11-25
- Last Rating: Strong
- Review Count: 4
- Graduated: No

---

# Real World Analogy
Finding the longest handshake chain through a family tree: at each person, the longest chain *through them* joins their deepest line down the left with their deepest line down the right. But to the person above, they can only offer ONE line (the deeper one).

## Core Insight
The return value (height, one downward arm) and the answer (left + right arms joined at a node) are different things — return height, track diameter in a global.

## Approach
Post-order DFS. Each call returns the height in nodes (null = 0, else 1 + max(left, right)). At each node the longest path through it is `left + right` EDGES; update a global max with it. Answer is the global after the root call.

## Mental Model

╔══════════════════════════════════════════╦══════════════════════════════════════════════════════╗
║ Decision                                 ║ Why                                                  ║
╠══════════════════════════════════════════╬══════════════════════════════════════════════════════╣
║ Post-order (children first)              ║ Node's path needs both child heights first           ║
╠══════════════════════════════════════════╬══════════════════════════════════════════════════════╣
║ Return height, not diameter              ║ Parent can extend only ONE arm; diameter doesn't     ║
║                                          ║ compose upward                                       ║
╠══════════════════════════════════════════╬══════════════════════════════════════════════════════╣
║ Diameter in a global                     ║ Return slot is taken by the height                   ║
╠══════════════════════════════════════════╬══════════════════════════════════════════════════════╣
║ null → 0, diam = left + right            ║ Height in nodes ⇒ arms already equal edges to this   ║
║                                          ║ node; NO +1 / +2 needed                              ║
╠══════════════════════════════════════════╬══════════════════════════════════════════════════════╣
║ Max over ALL nodes                       ║ Best path may not pass through the root              ║
╚══════════════════════════════════════════╩══════════════════════════════════════════════════════╝

## Pseudocode
```
diam = 0
height(node):
  if node is null: return 0
  l = height(node.left)
  r = height(node.right)
  diam = max(diam, l + r)      // edges through this node
  return 1 + max(l, r)         // nodes on longest downward arm

maxDiameter(root): diam = 0; height(root); return diam
```

## Complexity

### Time: O(n)

╔═══════════════════════╦════════════════╦══════════════════════════════════════════════╗
║ Component             ║ Cost           ║ Why                                          ║
╠═══════════════════════╬════════════════╬══════════════════════════════════════════════╣
║ Visit each node       ║ O(n)           ║ Each node entered EXACTLY once               ║
║ Work per node         ║ O(1)           ║ One add, one max, one return                 ║
║ Total                 ║ O(n)           ║ n visits × O(1)                              ║
╚═══════════════════════╩════════════════╩══════════════════════════════════════════════╝

### Space: O(h)

╔══════════════════╦══════════╦══════════════════════════════════════════════╗
║ Structure        ║ Size     ║ Why                                          ║
╠══════════════════╬══════════╬══════════════════════════════════════════════╣
║ Recursion stack  ║ O(h)     ║ Depth = tree height                          ║
║ Worst (skewed)   ║ O(n)     ║ h = n — stack overflow risk at ~10⁵+         ║
║ Best (balanced)  ║ O(log n) ║ h = log n                                    ║
╚══════════════════╩══════════╩══════════════════════════════════════════════╝

### Why Optimal
Every node can lie on the longest path, so all n nodes must be inspected — O(n) is a lower bound.

╔══════════════════════╦══════════════╦════════════════════════════════════════════╗
║ Algorithm / Approach ║ Time         ║ Note                                       ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ This solution        ║ O(n)         ║ One pass, height bubbles up                ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ Height() per node    ║ O(n²) worst  ║ Recomputes subtree heights repeatedly      ║
╚══════════════════════╩══════════════╩════════════════════════════════════════════╝

## Watch Out For
- **Units: nodes vs edges.** Ask the interviewer. Height in NODES (null=0) ⇒ `diam = l + r` gives EDGES. My first formula `1 + l + r` returned 4 instead of 3 on `[1,2,3,4,5]`.
- **Do NOT "fix" by changing the base case / using `2 + l + r`.** That breaks one-child nodes (`1 → 2` gave 2, true 1) — null can't be a free arm.
- Path need not pass through the root → max over every node, not just the root.
- Single node → 0; empty tree → 0.
- Skewed tree → recursion depth n; iterative post-order avoids stack overflow.
- Say "each node visited EXACTLY once" (not "at least once") — wording slipped here and on the previous problem.
- Debrief (2026-10-14): named n range, value range, `[]`, skewed, single node; missed asking edges-vs-nodes up front; did not trace edge cases through code. Value range is irrelevant here (values aren't used).

## Dry Run
Tree `[1,2,3,4,5]` (null → 0, `diam = l + r`):
```
4: l=0 r=0 → diam 0, returns 1
5: l=0 r=0 → diam 0, returns 1
2: l=1 r=1 → diam 2, returns 2
3: l=0 r=0 → diam 2, returns 1
1: l=2 r=1 → diam 3, returns 3
answer = 3   (path 4-2-1-3)
```
One-child check `1 → 2`: node 2 returns 1; node 1: l=1 r=0 → diam 1 ✓.

## Boiler Plate Template
```cpp
class Solution {
    int height(TreeNode* node, int& diam) {   // returns height in nodes
        if (!node) return 0;
        int l = height(node->left, diam);
        int r = height(node->right, diam);
        diam = max(diam, l + r);               // longest path THROUGH node, in edges
        return 1 + max(l, r);                  // one arm for the parent
    }
public:
    int maxDiameter(TreeNode* root) {
        int diam = 0;
        height(root, diam);
        return diam;
    }
};
```
