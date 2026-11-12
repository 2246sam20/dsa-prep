
# Validate Binary Search Tree — Medium
Problem Link: https://leetcode.com/problems/validate-binary-search-tree/
Solved Date: 2026-10-12
Pattern Tag: tree-dfs / bst-bounds
Time Spent: 19 min — wall-clock approx · target 30 min · ✅ under

## SRS Tracking
- Stage: 4
- Review Date: 2026-11-13
- Last Rating: Strong
- Review Count: 2
- Graduated: No

---

# Real World Analogy
A phonebook with nested sections: every page inside "M–P" must stay within M–P. Each deeper section only narrows the allowed range; no entry may break the range inherited from ALL its ancestors, not just its parent.

## Core Insight
Comparing a node only to its parent is not enough — every node must lie in an open interval `(lo, hi)` inherited from all ancestors, so pass the bounds down and tighten them at each step.

## Approach
DFS from the root with bounds `(LONG_MIN, LONG_MAX)`. A node is valid if `lo < val < hi`. Going left, `val` becomes the new upper bound; going right, `val` becomes the new lower bound. The tree is valid only if both subtrees are valid.

## Mental Model

╔══════════════════════════════════════════╦══════════════════════════════════════════════════════╗
║ Decision                                 ║ Why                                                  ║
╠══════════════════════════════════════════╬══════════════════════════════════════════════════════╣
║ Pass (lo, hi) down, not parent only      ║ A deep node must obey ALL ancestors (e.g. 3 under 4  ║
║                                          ║ under 5 must still be > 5)                           ║
╠══════════════════════════════════════════╬══════════════════════════════════════════════════════╣
║ Go left  → hi = node.val                 ║ Everything in left subtree must be < node            ║
║ Go right → lo = node.val                 ║ Everything in right subtree must be > node           ║
╠══════════════════════════════════════════╬══════════════════════════════════════════════════════╣
║ Strict comparisons (<=lo / >=hi fail)    ║ BST has no duplicates: equal values are invalid      ║
║                                          ║ (confirm this with the interviewer)                  ║
╠══════════════════════════════════════════╬══════════════════════════════════════════════════════╣
║ long bounds, not int                     ║ Node values span the full int range; INT_MIN/INT_MAX ║
║                                          ║ as "no bound" would wrongly reject valid nodes       ║
╠══════════════════════════════════════════╬══════════════════════════════════════════════════════╣
║ null → true                              ║ Empty subtree is vacuously valid                     ║
╚══════════════════════════════════════════╩══════════════════════════════════════════════════════╝

## Pseudocode
```
validate(node, lo, hi):
  if node is null: return true
  if node.val <= lo or node.val >= hi: return false
  return validate(node.left,  lo,       node.val)
     and validate(node.right, node.val, hi)

isValid(root) = validate(root, -inf, +inf)   // long bounds
```

## Complexity

### Time: O(N)

╔═══════════════════════╦════════════════╦══════════════════════════════════════════════╗
║ Component             ║ Cost           ║ Why                                          ║
╠═══════════════════════╬════════════════╬══════════════════════════════════════════════╣
║ Visit each node       ║ O(N)           ║ Each node entered once                       ║
║ Work per node         ║ O(1)           ║ Two comparisons + two calls                  ║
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
Every node must be inspected at least once to certify validity, so O(N) time is a lower bound.

╔══════════════════════╦══════════════╦════════════════════════════════════════════╗
║ Algorithm / Approach ║ Time         ║ Note                                       ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ This solution        ║ O(N), O(h) sp║ Bounds passed down                         ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ In-order traversal   ║ O(N), O(h) sp║ Valid iff in-order is strictly increasing; ║
║                      ║              ║ track prev (use long / pointer for prev)   ║
╚══════════════════════╩══════════════╩════════════════════════════════════════════╝

## Watch Out For
- Comparing only to parent → misses `[5,1,4,null,null,3,6]` (3 is left of 4 but < 5's right-subtree bound).
- `int` bounds → fails when a node equals INT_MIN / INT_MAX. Use `long`.
- `<` vs `<=`: duplicates are invalid — checks must be strict (confirm with interviewer).
- Left call updates `hi` only; right call updates `lo` only — don't swap.
- Debrief gap: only `[]` named as an edge case. Also test single node, duplicate equal to parent, skewed tree, INT_MAX node.

## Dry Run
Tree `[5,1,4,null,null,3,6]`:
```
validate(5, -inf, +inf)  5 in range → go on
  left : validate(1, -inf, 5)   1 in range → children null → true
  right: validate(4, 5, +inf)   4 <= 5 → out of bounds → false
true && false → false
```

## Boiler Plate Template
```cpp
bool validate(TreeNode* node, long lo, long hi) {
    if (!node) return true;
    if (node->val <= lo || node->val >= hi) return false;
    return validate(node->left,  lo,        node->val) &&
           validate(node->right, node->val, hi);
}
// call: validate(root, LONG_MIN, LONG_MAX);
```
