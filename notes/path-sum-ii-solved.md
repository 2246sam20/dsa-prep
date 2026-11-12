# Path Sum II — Medium
Problem Link: https://leetcode.com/problems/path-sum-ii/
Solved Date: 2026-10-17
Pattern Tag: tree-dfs / backtracking-path
Time Spent: 25 min — self-reported (wall-clock 38 incl. debrief) · target 30 min · ✅ under

## SRS Tracking
- Stage: 4
- Review Date: 2026-11-24
- Last Rating: Strong
- Review Count: 2
- Graduated: No

---

# Real World Analogy
Hiking every trail from the trailhead to a dead end with a pedometer: add each step as you walk, note the route in a logbook, and when you turn back, erase the last entry. If the pedometer already exceeds your goal (all steps are positive), turn back early.

## Core Insight
"All root-to-leaf paths" = DFS that carries a shared `path` and running sum, records a copy at a matching leaf, and undoes its push on the way out. Positive values make `curr > target` a safe prune.

## Approach
DFS with a shared `path` vector and a running `curr`. On entering a node: add its value to `curr`, push it to `path`. If `curr > target`, undo and return. At a leaf with `curr == target`, copy `path` into the answer. Otherwise recurse left and right. Pop on every exit.

## Mental Model

╔══════════════════════════════════════════╦══════════════════════════════════════════════════════╗
║ Decision                                 ║ Why                                                  ║
╠══════════════════════════════════════════╬══════════════════════════════════════════════════════╣
║ Shared `path` by reference               ║ One vector reused; no per-call copy of the path      ║
║ push on entry, pop on EVERY exit         ║ Prune, leaf-match and normal return all must undo    ║
║ Copy `path` only at a matching leaf      ║ Copy cost paid only for real answers                 ║
║ `curr` passed by value                   ║ Auto-restores on return; no manual undo needed       ║
║ Prune `curr > target`                    ║ Valid ONLY for positive values                       ║
║ Leaf = no left AND no right              ║ A node with one child is NOT a leaf                  ║
╚══════════════════════════════════════════╩══════════════════════════════════════════════════════╝

## Pseudocode
```
backtrack(node, curr, path):
  if node is null: return
  curr += node.val
  path.push(node.val)
  if curr > target:            // positives only
    path.pop(); return
  if node is leaf and curr == target:
    ans.add(copy of path)
  else:
    backtrack(node.left, curr, path)
    backtrack(node.right, curr, path)
  path.pop()
```

## Complexity

### Time: O(n) traversal + copy cost (O(n²) worst case)

╔═══════════════════════╦════════════════╦══════════════════════════════════════════════╗
║ Component             ║ Cost           ║ Why                                          ║
╠═══════════════════════╬════════════════╬══════════════════════════════════════════════╣
║ Traversal             ║ O(n)           ║ Each node visited once                       ║
║ Copying matched paths ║ O(L × H)       ║ L matching leaves, each path length ≤ H      ║
║ Total, balanced       ║ O(n log n)     ║ ~n/2 leaves × log n depth                    ║
║ Total, worst case     ║ O(n²)          ║ Spine of n/3 + n/3 leaves hanging off the    ║
║                       ║                ║ bottom, all matching: n/3 × n/3              ║
╚═══════════════════════╩════════════════╩══════════════════════════════════════════════╝

### Space: O(h) auxiliary (O(n) worst case), O(n²) including output

╔══════════════════╦══════════╦══════════════════════════════════════════════╗
║ Structure        ║ Size     ║ Why                                          ║
╠══════════════════╬══════════╬══════════════════════════════════════════════╣
║ Recursion stack  ║ O(h)     ║ Depth of the tree                            ║
║ `path` vector    ║ O(h)     ║ Holds at most one root-to-node path          ║
║ `ans` (output)   ║ O(n²)    ║ Worst case; EXCLUDED by convention           ║
╚══════════════════╩══════════╩══════════════════════════════════════════════╝

### Why Optimal
Every node must be inspected, and every returned path must be written out, so output size bounds the time from below.

╔══════════════════════╦══════════════╦════════════════════════════════════════════╗
║ Algorithm / Approach ║ Time         ║ Note                                       ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ This solution        ║ O(n) + copy  ║ Shared path, copy only at matching leaves  ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ Copy path per call   ║ O(n²) always ║ Pass path by value; wasteful               ║
╚══════════════════════╩══════════════╩════════════════════════════════════════════╝

## Watch Out For
- Pop on EVERY exit path (prune, leaf match, normal return); a missed pop corrupts later paths.
- Path order: `path` is root→leaf. Don't write it as `[3,5]`.
- The prune `curr > target` breaks with negative values (LeetCode's original allows them). With negatives, drop the prune and check only at leaves.
- Space: separate auxiliary O(h) from output O(n²). State which you mean.
- Leaf means no left AND no right. Checking only `curr == target` at any node is wrong.

## Dry Run
`root = [5,3,8,2,4,null,6,1]`, `target = 11`
```
f(5,0,[])         sum 5  → path [5]
 f(3,5,[5])       sum 8  → [5,3]
  f(2,8,[5,3])    sum 10 → [5,3,2]
   f(1,10,...)    sum 11, leaf, == 11 → ans += [5,3,2,1]; pop 1
  pop 2
  f(4,8,[5,3])    sum 12 > 11 → prune; pop 4
 pop 3
 f(8,5,[5])       sum 13 > 11 → prune (6 never visited)
```
Result: `[[5,3,2,1]]`

## Boiler Plate Template
Use for: all root-to-leaf paths with a condition (path sum, path to target, collect leaf paths).

```cpp
void backtrack(TreeNode* node, int curr, int target,
               vector<int>& path, vector<vector<int>>& ans) {
    if (!node) return;
    curr += node->val;
    path.push_back(node->val);
    // optional prune: if (curr > target) { path.pop_back(); return; }  // positives only
    if (!node->left && !node->right) {
        if (curr == target) ans.push_back(path);   // copy at leaf
    } else {
        backtrack(node->left, curr, target, path, ans);
        backtrack(node->right, curr, target, path, ans);
    }
    path.pop_back();                               // undo on every exit
}
```
