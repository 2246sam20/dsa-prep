---

# Word Search — Medium
Problem Link: https://leetcode.com/problems/word-search/
Solved Date: 2026-10-21
Pattern Tag: backtracking / grid-search
Time Spent: 47 min — wall-clock · target 30 min · ⚠️ over

## SRS Tracking
- Stage: 3
- Review Date: 2026-11-24
- Last Rating: Strong
- Review Count: 4
- Graduated: No

---

# Real World Analogy
- Spelling a word by stepping on floor tiles, dropping a chalk mark on each tile you stand on. Hit a dead end and you walk back, wiping each mark so another route can use that tile.

## Core Insight
Try every cell as a start, DFS to the next matching letter, and mark a cell while it's on the current path and un-mark it on the way back, so other paths can reuse it.

## Approach
Loop over every cell as a possible start. From a cell that matches `word[idx]`, mark it, try the 4 neighbours for `word[idx+1]`, then restore the cell. Return true the moment `idx == word.size()`.

## Mental Model

╔══════════════════════════════════════════╦══════════════════════════════════════════════════════╗
║ Decision                                 ║ Why                                                  ║
╠══════════════════════════════════════════╬══════════════════════════════════════════════════════╣
║ DFS, not BFS                             ║ Need ONE full path; DFS goes deep and backs out      ║
║ Mark cell before exploring neighbours    ║ A cell may be used at most once per path             ║
║ Un-mark after neighbours (every exit)    ║ Other paths (other branches / starts) may reuse it   ║
║ '#' in-place marker                      ║ No vis array; '#' fails the letter match for free    ║
║ Base case idx == size BEFORE bounds      ║ word[idx] is out of range once everything matched    ║
║ Loop all cells as starts                 ║ The word can begin anywhere                          ║
╚══════════════════════════════════════════╩══════════════════════════════════════════════════════╝

## Pseudocode
```
exist(board, word):
  for every cell (i, j):
    if dfs(i, j, 0): return true
  return false

dfs(r, c, idx):
  if idx == word.size(): return true
  if out of bounds or board[r][c] != word[idx]: return false
  saved = board[r][c]; board[r][c] = '#'        // mark
  found = dfs(r+1,c,idx+1) || dfs(r-1,c,idx+1)
       || dfs(r,c+1,idx+1) || dfs(r,c-1,idx+1)
  board[r][c] = saved                           // un-mark on EVERY exit
  return found
```

## Complexity

### Time: O(N·M·3^L)   (L = word length)

╔═══════════════════════╦════════════════╦══════════════════════════════════════════════╗
║ Component             ║ Cost           ║ Why                                          ║
╠═══════════════════════╬════════════════╬══════════════════════════════════════════════╣
║ Start cells           ║ O(N·M)         ║ Every cell is tried as a start               ║
║ Paths per start       ║ O(3^L)         ║ ≤3 choices per step (came-from cell is       ║
║                       ║                ║ marked), 4 at the first step                 ║
║ Work per call         ║ O(1)           ║ 4 neighbour checks (constant)                ║
║ Total                 ║ O(N·M·3^L)     ║ Branching MULTIPLIES per level; it is not    ║
║                       ║                ║ 4·L. Letter mismatch prunes heavily in       ║
║                       ║                ║ practice, but the worst case is exponential  ║
╚═══════════════════════╩════════════════╩══════════════════════════════════════════════╝

### Space: O(L)

╔══════════════════╦══════════════╦══════════════════════════════════════════════╗
║ Structure        ║ Size         ║ Why                                          ║
╠══════════════════╬══════════════╬══════════════════════════════════════════════╣
║ Recursion stack  ║ O(min(L,NM)) ║ Depth stops at L; also ≤ N·M (no reuse)      ║
║ Visited          ║ O(1) extra   ║ In-place '#' marker. A separate vis array    ║
║                  ║              ║ would add O(N·M)                             ║
╚══════════════════╩══════════════╩══════════════════════════════════════════════╝

### Why Optimal
Finding a simple path that spells a given word has no known polynomial algorithm in general, so exponential-in-L backtracking is the standard answer; the lever is pruning on letter mismatch.

╔══════════════════════╦══════════════╦════════════════════════════════════════════╗
║ Algorithm / Approach ║ Time         ║ Note                                       ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ This solution        ║ O(NM·3^L)    ║ In-place marker, O(L) space                ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ Separate vis array   ║ O(NM·3^L)    ║ Same time, +O(N·M) space, board untouched  ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ Trie over the grid   ║ —            ║ Word Search II (many words), not this one  ║
╚══════════════════════╩══════════════╩════════════════════════════════════════════╝

## Watch Out For
- Time is O(N·M·3^L), NOT O(N·M·4·L). Each call branches, so the cost multiplies. (Missed in session.)
- Check `idx == word.size()` BEFORE the bounds and letter checks, since `word[idx]` is out of range after the last match.
- Un-mark on EVERY exit. Returning early on success without restoring leaves '#' on the caller's board.
- Mark before the neighbour calls, restore after. Never the other way round.
- '#' as the marker assumes it's not in the alphabet, and it mutates the input temporarily.
- Stack depth is bounded by L (and N·M), so space is not O(N·M) just because the grid is.

## Dry Run
board = `[[A,B,C,E],[S,F,C,S],[A,D,E,E]]`, word = `"ABCB"` → false
- Start (0,0)=A, mark → (0,1)=B, mark → (0,2)=C, mark. Next needs `B`: (0,1) marked '#', (0,3)=E, (1,2)=C → none → return false.
- Un-mark (0,2), back at (0,1): other C neighbours? (1,1)=F, (0,0) marked → none. Un-mark (0,1).
- Back at (0,0): (1,0)=S is not B → none. Un-mark (0,0).
- Next start with A: (2,0): neighbours (1,0)=S, (2,1)=D, neither is B → false.
- No start works → return false.

## Boiler Plate Template
Grid DFS with mark / un-mark (match-index version).

```cpp
class Solution {
public:
    bool exist(vector<vector<char>>& board, string word) {
        for (int i = 0; i < board.size(); i++)
            for (int j = 0; j < board[0].size(); j++)
                if (dfs(board, word, i, j, 0)) return true;
        return false;
    }

private:
    // can word[idx..] be matched starting at cell (r, c)?
    bool dfs(vector<vector<char>>& board, const string& word, int r, int c, int idx) {
        if (idx == word.size()) return true;                       // matched every letter
        if (r < 0 || c < 0 || r >= board.size() || c >= board[0].size()) return false;
        if (board[r][c] != word[idx]) return false;                // wrong letter or visited ('#')

        char saved = board[r][c];
        board[r][c] = '#';                                         // mark visited

        bool found = dfs(board, word, r + 1, c, idx + 1) ||
                     dfs(board, word, r - 1, c, idx + 1) ||
                     dfs(board, word, r, c + 1, idx + 1) ||
                     dfs(board, word, r, c - 1, idx + 1);

        board[r][c] = saved;                                       // un-mark (backtrack)
        return found;
    }
};
```
