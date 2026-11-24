
# Calculate Tilt (Binary Tree Tilt) — Easy
Problem Link: https://www.hellointerview.com/learn/code/depth-first-search/calculate-tilt (LeetCode: https://leetcode.com/problems/binary-tree-tilt/)
Solved Date: 2026-10-13
Pattern Tag: tree-dfs / post-order-global
Time Spent: 18 min — wall-clock approx · target 15 min · ⚠️ over (~5 min of it was the post-solve debrief)

## SRS Tracking
- Stage: 5
- Review Date: 2026-12-26
- Last Rating: Strong
- Review Count: 3
- Graduated: No

---

# Real World Analogy
A company org chart where each manager reports how lopsided their two teams' payrolls are. To compare, every manager first needs each team's total payroll handed up from below — so reports flow bottom-up, and a running tally of "lopsidedness" is kept on the side.

## Core Insight
The value the parent needs (subtree sum) is the return value; the answer (sum of tilts) is a separate running total — so do post-order, compute `|left − right|` into a global, and return `left + right + val`.

## Approach
DFS to the bottom first. At each node, get the left and right subtree sums from the recursive calls, add `|left − right|` to a global `tilt`, then return `left + right + node.val` to the parent. Null returns 0. Answer is the global after the root call.

## Mental Model

╔══════════════════════════════════════════╦══════════════════════════════════════════════════════╗
║ Decision                                 ║ Why                                                  ║
╠══════════════════════════════════════════╬══════════════════════════════════════════════════════╣
║ Post-order (children first)              ║ Node's tilt needs both subtree sums before it        ║
╠══════════════════════════════════════════╬══════════════════════════════════════════════════════╣
║ Return subtree SUM, not tilt             ║ Parent needs sums; tilt is not composable upward     ║
╠══════════════════════════════════════════╬══════════════════════════════════════════════════════╣
║ Tilt accumulated in a global             ║ Return slot is taken by the sum — answer lives apart ║
╠══════════════════════════════════════════╬══════════════════════════════════════════════════════╣
║ null → 0                                 ║ Missing subtree sums to 0; leaf tilt = |0−0| = 0     ║
╚══════════════════════════════════════════╩══════════════════════════════════════════════════════╝

## Pseudocode
```
tilt = 0
sum(node):
  if node is null: return 0
  l = sum(node.left)
  r = sum(node.right)
  tilt += |l - r|
  return l + r + node.val

calculateTilt(root): tilt = 0; sum(root); return tilt
```

## Complexity

### Time: O(N)

╔═══════════════════════╦════════════════╦══════════════════════════════════════════════╗
║ Component             ║ Cost           ║ Why                                          ║
╠═══════════════════════╬════════════════╬══════════════════════════════════════════════╣
║ Visit each node       ║ O(N)           ║ Each node entered exactly once               ║
║ Work per node         ║ O(1)           ║ One abs, one add, one return                 ║
║ Total                 ║ O(N)           ║ N visits × O(1)                              ║
╚═══════════════════════╩════════════════╩══════════════════════════════════════════════╝

### Space: O(h)

╔══════════════════╦══════════╦══════════════════════════════════════════════╗
║ Structure        ║ Size     ║ Why                                          ║
╠══════════════════╬══════════╬══════════════════════════════════════════════╣
║ Recursion stack  ║ O(h)     ║ Depth = tree height                          ║
║ Worst (skewed)   ║ O(N)     ║ h = N                                        ║
║ Best (balanced)  ║ O(log N) ║ h = log N                                    ║
╚══════════════════╩══════════╩══════════════════════════════════════════════╝

### Why Optimal
Every node's value contributes to some ancestor's tilt, so all N nodes must be read — O(N) is a lower bound.

╔══════════════════════╦══════════════╦════════════════════════════════════════════╗
║ Algorithm / Approach ║ Time         ║ Note                                       ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ This solution        ║ O(N), O(h) sp║ One pass, sum bubbles up                   ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ Recompute sums/node  ║ O(N²) worst  ║ Separate sum() per node — redundant        ║
╚══════════════════════╩══════════════╩════════════════════════════════════════════╝

## Watch Out For
- Return the SUM, accumulate the TILT in the global. Don't return the tilt.
- **Reset the global per call.** `tilt` as a member is never cleared — a second `calculateTilt` on the same object returns an inflated total (LeetCode reuses the object). Set `tilt = 0` at the start of `calculateTilt`.
- Use `long` if values/sums can be large — subtree sums and the total tilt can overflow `int`. Ask the value range and N.
- Large skewed tree → recursion depth N; ask N (stack overflow risk at ~10⁵+).
- Debrief gap (2026-10-13): named only value range + null root. Also state: single node (→ 0), negatives, skewed, repeat-call state, overflow. Said "my code handles all of these" without answering — it did not (state reset).

## Dry Run
Tree `[5,1,3]`:
```
dfs(5)
├─ dfs(1): dfs(null)=0, dfs(null)=0 → tilt += 0 → return 1
├─ dfs(3): dfs(null)=0, dfs(null)=0 → tilt += 0 → return 3
├─ left=1, right=3 → tilt += |1-3| = 2 (total 2)
└─ return 1 + 3 + 5 = 9
answer = 2
```

## Boiler Plate Template
```cpp
class Solution {
    int tilt = 0;
    int sum(TreeNode* node) {            // returns subtree sum
        if (!node) return 0;
        int l = sum(node->left);
        int r = sum(node->right);
        tilt += abs(l - r);              // answer tracked in global
        return l + r + node->val;        // value the parent needs
    }
public:
    int calculateTilt(TreeNode* root) {
        tilt = 0;                        // reset per call
        sum(root);
        return tilt;
    }
};
```
