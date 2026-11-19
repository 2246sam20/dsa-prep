---

# Generate Parentheses — Medium
Problem Link: https://leetcode.com/problems/generate-parentheses/
Solved Date: 2026-10-29
Pattern Tag: backtracking / constraint-pruned-build
Time Spent: 30 min — wall-clock approx · target 30 min · ✅ at target

## SRS Tracking
- Stage: 3
- Review Date: 2026-11-24
- Last Rating: Strong
- Review Count: 3
- Graduated: No

---

# Real World Analogy
- Walking through a row of doors: you can only walk OUT through a door you have already walked IN through. You may keep entering new doors until you have used all n, but you may leave only while at least one is still open.

## Core Insight
Never generate invalid strings: allow `(` while `open < n`, allow `)` only while `close < open`, and every leaf at depth 2n is automatically well-formed.

## Approach
Fill 2n slots left to right; each slot is `(` or `)`. Gate each choice with a count check so the tree only contains valid prefixes. At `curr == 2n` save the string.

## Mental Model

╔══════════════════════════════════════════╦══════════════════════════════════════════════════════╗
║ Decision                                 ║ Why                                                  ║
╠══════════════════════════════════════════╬══════════════════════════════════════════════════════╣
║ State = (curr, open, comb)               ║ close is derived: close = curr - open                ║
║ Pick '(' iff open < n                    ║ at most n opens in the whole string                  ║
║ Pick ')' iff (curr - open) < open        ║ a close needs an unmatched open before it            ║
║ Save at curr == 2n                       ║ pruning guarantees the string is already valid       ║
║ No explicit undo (comb by value)         ║ each call owns its copy; with string& you must pop   ║
╚══════════════════════════════════════════╩══════════════════════════════════════════════════════╝

## Pseudocode
```
backtrack(curr, open, comb):
  if curr == 2n: save comb; return
  if open < n:            backtrack(curr+1, open+1, comb + '(')
  if curr - open < open:  backtrack(curr+1, open,   comb + ')')
```

## Complexity

### Time: O(4^n / √n)

╔═══════════════════════╦════════════════╦══════════════════════════════════════════════╗
║ Component             ║ Cost           ║ Why                                          ║
╠═══════════════════════╬════════════════╬══════════════════════════════════════════════╣
║ Leaves                ║ C_n ≈ 4^n/n^1.5 ║ Catalan number: count of valid strings      ║
║ Length of each string ║ O(n)           ║ 2n chars to build/copy per answer            ║
║ Total                 ║ O(4^n / √n)    ║ C_n · n; by-value comb adds ~×n per node     ║
╚═══════════════════════╩════════════════╩══════════════════════════════════════════════╝

Unpruned tree would be 2^(2n) = 4^n leaves (NOT 2^n).

### Space: O(n) with string&, O(n²) with by-value string

╔══════════════════╦══════════╦══════════════════════════════════════════════╗
║ Structure        ║ Size     ║ Why                                          ║
╠══════════════════╬══════════╬══════════════════════════════════════════════╣
║ Recursion stack  ║ O(n)     ║ depth is 2n frames                           ║
║ comb by value    ║ O(n²)    ║ each of 2n frames holds a string up to 2n    ║
║ Output           ║ O(4^n/√n)║ C_n strings × 2n chars; excluded by convention║
╚══════════════════╩══════════╩══════════════════════════════════════════════╝

### Why Optimal
The output alone is C_n strings of length 2n, so any algorithm needs Ω(4^n / √n) work.

╔══════════════════════╦══════════════╦════════════════════════════════════════════╗
║ Algorithm / Approach ║ Time         ║ Note                                       ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ This (prune on build)║ O(4^n/√n)    ║ every node extends to a valid answer       ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ Generate all, filter ║ O(n · 4^n)   ║ 2^(2n) strings, validate each in O(n)      ║
╚══════════════════════╩══════════════╩════════════════════════════════════════════╝

## Watch Out For
- Time is 4^n/√n (Catalan), not 2^n. Unpruned is 2^(2n).
- Space: `comb` by value makes the stack O(n²); `string&` + push/pop gives O(n).
- close count = `curr - open` (slots filled minus opens), NOT `total - open`. Wrong version dead-ends at n=1 ("()" never built).
- Save only at `curr == 2n`; no extra validity check needed because both branches are gated.
- Both branches can be taken in the same call (no else): they are independent choices.

## Dry Run
n = 2 (total slots 4):
```
f(0,0,"")
└─ '(' → f(1,1,"(")            ')' ✗ (0 < 1 false)
   ├─ '(' → f(2,2,"((")
   │   ├─ '(' ✗ (2 < 2 false)
   │   └─ ')' → f(3,2,"(()")
   │       ├─ '(' ✗
   │       └─ ')' → f(4,2,"(())")  ✔
   └─ ')' → f(2,1,"()")
       ├─ '(' → f(3,2,"()(")
       │   ├─ '(' ✗
       │   └─ ')' → f(4,2,"()()")  ✔
       └─ ')' ✗ (1 < 1 false)
```
Verified in code: counts n=1..8 are 1, 2, 5, 14, 42, 132, 429, 1430 (Catalan), all valid and unique.

## Boiler Plate Template
Build a string of fixed length 2n where each prefix must satisfy a count constraint.

```cpp
class Solution {
    int n = 0;
public:
    vector<string> generateParenthesis(int n) {
        this->n = n;
        vector<string> ans;
        string comb;
        backtrack(0, 0, comb, ans);
        return ans;
    }

private:
    // curr = slots filled, open = '(' used so far, close = curr - open
    void backtrack(int curr, int open, string& comb, vector<string>& ans) {
        if (curr == 2 * n) {                       // all slots filled
            ans.push_back(comb);
            return;
        }
        if (open < n) {                            // can still open
            comb.push_back('(');
            backtrack(curr + 1, open + 1, comb, ans);
            comb.pop_back();                       // undo
        }
        if (curr - open < open) {                  // an open is waiting to be closed
            comb.push_back(')');
            backtrack(curr + 1, open, comb, ans);
            comb.pop_back();                       // undo
        }
    }
};
```
(Solved version passed `string comb` by value: no undo needed, O(n²) stack.)
