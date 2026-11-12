# Group 6 — Backtracking
# Patterns: Path-tracking DFS · Skeleton take/skip · Grid search mark/un-mark · Constraint-pruned build · more variants added as solved
# Prerequisite: Group 3 (Tree DFS), Group 4 (DFS on graph)
# Daily read: open this when a problem says "all paths / all combinations" (3 min)

---

## ── TREE PATH-TRACKING (all root-to-leaf paths) ────────────────────────────
# Real world: hiking every trail with a logbook — write each step down, erase it when you turn back.
# Use when: collect/count every root-to-leaf path that satisfies a condition (path sum, binary tree paths).
# Card: path-sum-ii-solved.md

```java
void backtrack(TreeNode node, int curr, int target,
               List<Integer> path, List<List<Integer>> ans) {
    if (node == null) return;
    curr += node.val;                       // curr by value: auto-restores on return
    path.add(node.val);                     // choose
    // optional prune: if (curr > target) { path.remove(path.size() - 1); return; }  // positives ONLY
    if (node.left == null && node.right == null) {
        if (curr == target) ans.add(new ArrayList<>(path));   // COPY at the leaf
    } else {
        backtrack(node.left,  curr, target, path, ans);
        backtrack(node.right, curr, target, path, ans);
    }
    path.remove(path.size() - 1);           // un-choose on EVERY exit
}
```

⚠️ Watch out:
- Pop on EVERY exit (prune, leaf match, normal return). A missed pop corrupts later paths.
- Copy `path` when saving (`new ArrayList<>(path)`); adding the reference stores a list that keeps mutating.
- Leaf = no left AND no right. A node with one child is not a leaf.
- Prune `curr > target` is valid only for positive values. With negatives, drop it and check at leaves only.
- Complexity: time O(n) + copy cost (O(n log n) balanced, O(n²) worst case). Auxiliary space O(h); output O(n²) is excluded by convention.

---

## ── SKELETON (take / skip — subsets) ───────────────────────────────────────
# Real world: packing a bag — for each item decide "in" or "stays home"; every full set of decisions is one answer.
# Use when: generate ALL subsets / include-exclude combinations of a unique-element array.
# Card: subsets-solved.md

```java
void backtrack(int ind, int[] nums, List<Integer> path, List<List<Integer>> ans) {
    if (ind == nums.length) {
        ans.add(new ArrayList<>(path));         // COPY at the leaf only
        return;
    }
    path.add(nums[ind]);                        // take
    backtrack(ind + 1, nums, path, ans);
    path.remove(path.size() - 1);               // undo
    backtrack(ind + 1, nums, path, ans);        // skip
}
```

⚠️ Watch out:
- Record ONLY at the leaf (`ind == n`). Recording at every call too gives duplicates.
- Pop before the skip branch; a missed pop leaks the taken element into later subsets.
- Copy `path` when saving (`new ArrayList<>(path)`).
- Complexity: time O(n · 2ⁿ) (2ⁿ leaves × Θ(n) copy). Auxiliary space O(n); output O(n · 2ⁿ) excluded by convention.
- Duplicates in input (Subsets II) need sort + skip-same-value-at-same-level; this version assumes unique elements.

---

## ── GRID SEARCH (mark / un-mark — word search) ─────────────────────────────
# Real world: spelling a word by stepping on floor tiles with chalk — mark the tile you stand on, wipe it when you retreat.
# Use when: find a path through a grid (4 directions) matching a sequence, each cell used at most once per path.
# Card: word-search-solved.md

```java
boolean exist(char[][] board, String word) {
    for (int i = 0; i < board.length; i++)
        for (int j = 0; j < board[0].length; j++)
            if (dfs(board, word, i, j, 0)) return true;      // every cell is a possible start
    return false;
}

boolean dfs(char[][] board, String word, int r, int c, int idx) {
    if (idx == word.length()) return true;                   // BEFORE bounds: word.charAt(idx) is invalid here
    if (r < 0 || c < 0 || r >= board.length || c >= board[0].length) return false;
    if (board[r][c] != word.charAt(idx)) return false;       // wrong letter OR visited ('#')

    char saved = board[r][c];
    board[r][c] = '#';                                       // mark
    boolean found = dfs(board, word, r + 1, c, idx + 1)
                 || dfs(board, word, r - 1, c, idx + 1)
                 || dfs(board, word, r, c + 1, idx + 1)
                 || dfs(board, word, r, c - 1, idx + 1);
    board[r][c] = saved;                                     // un-mark on EVERY exit
    return found;
}
```

⚠️ Watch out:
- Check `idx == word.length()` BEFORE bounds and letter checks.
- Un-mark on EVERY exit. Returning early on success without restoring leaves '#' on the caller's board.
- Mark before the neighbour calls, restore after.
- '#' marker assumes it's not in the alphabet; a separate `vis` array avoids mutating the input at +O(N·M) space.
- Complexity: time O(N·M·3^L) (≤3 choices per step, branching multiplies — NOT 4·L). Space O(L) stack (min(L, N·M)).

---

## ── CONSTRAINT-PRUNED BUILD (fixed-length string, count gates — generate parentheses) ──
# Real world: walking through doors — you can leave only through a door you already entered, and you enter at most n doors.
# Use when: build every sequence of fixed length where each prefix must satisfy a count rule (balanced brackets, bounded counts).
# Card: generate-parentheses-solved.md

```java
void backtrack(int curr, int open, int n, StringBuilder comb, List<String> ans) {
    if (curr == 2 * n) {                        // all slots filled; prefix rules guarantee it's valid
        ans.add(comb.toString());               // toString() copies
        return;
    }
    if (open < n) {                             // can still open
        comb.append('(');
        backtrack(curr + 1, open + 1, n, comb, ans);
        comb.deleteCharAt(comb.length() - 1);   // undo
    }
    if (curr - open < open) {                   // close = curr - open; need an unmatched open
        comb.append(')');
        backtrack(curr + 1, open, n, comb, ans);
        comb.deleteCharAt(comb.length() - 1);   // undo
    }
}
```

⚠️ Watch out:
- close = `curr - open` (slots filled minus opens), NOT `total - open`. The wrong version dead-ends at n=1.
- Two independent `if`s, not `else`: both branches can run in the same call.
- Gate every choice instead of filtering at the leaf, so no dead-end nodes exist and every leaf is valid.
- Undo after each branch when using a shared builder. A by-value String needs no undo but makes the stack O(n²).
- Complexity: time O(4^n / √n) (Catalan C_n leaves × O(n) per string; unpruned would be 4^n). Auxiliary space O(n) with a shared builder.

---

## Solved Card Examples
- Tree path-tracking: `path-sum-ii-solved.md`
- Skeleton take/skip (subsets): `subsets-solved.md`
- Grid search mark/un-mark (word search): `word-search-solved.md`
- Constraint-pruned build (generate parentheses): `generate-parentheses-solved.md`
