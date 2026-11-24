# Word Break — Medium
Problem Link: https://leetcode.com/problems/word-break/ (HelloInterview: https://www.hellointerview.com/learn/code/dynamic-programming/word-break)
Solved Date: 2026-11-02
Pattern Tag: dp-1d / partition-dict-existence
Time Spent: 24 min — wall-clock approx · target 30 min · ✅ under

## SRS Tracking
- Stage: 3
- Review Date: 2026-11-29
- Last Rating: Strong
- Review Count: 3
- Graduated: No

---

# Real World Analogy
Laying tiles (dictionary words) end-to-end along a strip of length n: standing at square i, ask "can I tile from here to the end?" — try every tile that fits starting here, and only the ones whose *remaining strip* is also tileable count.

## Core Insight
Define `f(i)` = can the suffix `s[i..n-1]` be segmented; try every first word `s[i..j]` and OR together `s[i..j] ∈ dict && f(j+1)`, with `f(n) = true` (empty suffix). Many `i` are reached from several earlier splits, so memoize on `i`.

## Approach
Stand at index `i`, try each end `j` from `i` to `n-1`. If `s[i..j]` is a dictionary word, recurse on `j+1`; first success short-circuits. Cache the answer per `i` (it depends only on `i`) so each suffix is solved once.

## Mental Model

╔══════════════════════════════════════════╦══════════════════════════════════════════════════════╗
║ Decision                                 ║ Why                                                  ║
╠══════════════════════════════════════════╬══════════════════════════════════════════════════════╣
║ State = start index i (suffix)           ║ Feasibility of the rest depends only on where it starts ║
║ Try every end j in [i, n-1]              ║ The first word's length is unknown → all candidates  ║
║ Gate: word ∈ dict AND f(j+1)             ║ A valid word is useless if the remainder can't split ║
║ Base f(n) = true                         ║ Empty suffix = nothing left to place = success       ║
║ Break on first true                      ║ Existence question, not counting → short-circuit     ║
║ Memoize on i (tri-state -1/0/1)          ║ false must be cached too, or failures re-explore     ║
║ unordered_set for dict                   ║ O(1) average membership (cost scales with word length) ║
╚══════════════════════════════════════════╩══════════════════════════════════════════════════════╝

## Pseudocode
```
f(i):
  if i == n: return true               // empty suffix
  if memo[i] cached: return it
  ok = false
  for j in i..n-1:
    if s[i..j] in dict and f(j+1):
      ok = true; break
  return memo[i] = ok
answer = f(0)
```

## Complexity

### Time: O(n³)  (O(n · L²) if `j` is capped at the longest word length L)

╔═══════════════════════╦════════════════╦══════════════════════════════════════════════╗
║ Component             ║ Cost           ║ Why                                          ║
╠═══════════════════════╬════════════════╬══════════════════════════════════════════════╣
║ States                ║ O(n)           ║ one per start index, each computed once      ║
║ Splits per state      ║ O(n)           ║ loop j from i to n-1                         ║
║ substr + hash/lookup  ║ O(n)           ║ copy up to n chars, hash is O(length) (missed in session) ║
║ Total                 ║ O(n³)          ║ n states × n splits × n per substring        ║
╚═══════════════════════╩════════════════╩══════════════════════════════════════════════╝

### Space: O(n)  (excluding the dictionary, which is input)

╔══════════════════╦══════════╦══════════════════════════════════════════════╗
║ Structure        ║ Size     ║ Why                                          ║
╠══════════════════╬══════════╬══════════════════════════════════════════════╣
║ memo array       ║ O(n)     ║ one int per index                            ║
║ recursion stack  ║ O(n)     ║ f(0) → f(j+1) … up to n deep (all 1-char words) ║
║ temp substring   ║ O(n)     ║ one live word at a time                      ║
║ dict set         ║ O(Σ|w|)  ║ total chars in wordDict — NOT O(k)           ║
╚══════════════════╩══════════╩══════════════════════════════════════════════╝

### Why Optimal
Every character must be examined (Ω(n)); checking all split points per index is the straightforward bound. Bottom-up drops the stack but `dp` stays O(n) — space asymptotics unchanged.

╔══════════════════════╦══════════════╦════════════════════════════════════════════╗
║ Algorithm / Approach ║ Time         ║ Note                                       ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ This solution (memo) ║ O(n³) / O(n) ║ recursion stack + memo                     ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ Plain recursion      ║ O(2^n)       ║ "aaa…ab" with {a,aa,aaa} re-explores suffixes ║
║ Bottom-up dp[0..n]   ║ O(n³) / O(n) ║ no stack; dp[i]= prefix i segmentable      ║
║ Cap j by max word len║ O(n·L²)      ║ skip splits longer than any word           ║
╚══════════════════════╩══════════════╩════════════════════════════════════════════╝

## Watch Out For
- **Cost of `substr` + hashing is O(length)** — don't count a set lookup as O(1) when the key is a long string (the session miss).
- Cache **false** results too: use -1 / 0 / 1, not a bool, or failing suffixes are recomputed.
- Base case `f(n) = true` (empty suffix); memo array size is `n` if the base is handled before indexing.
- Reuse of words is allowed → `f(j+1)` may pick the same word again.
- Adversarial input: `"aaaa…ab"` with `{a, aa, aaa}` — no memo → exponential; memo makes it polynomial.
- Cap `j` at the longest dictionary word to prune most splits.

## Dry Run
`s = "hellointerview"`, dict `{hello, interview}`:
- f(0): `h,he,hel,hell` ∉ dict; `hello` ∈ dict → f(5)
  - f(5): `i … intervie` ∉ dict; `interview` ∈ dict → f(14) = true (base)
  - f(5) = true
- f(0) = **true**

`s = "catsandog"`, dict `{cats,dog,sand,and,cat}`:
- f(0): `cat` → f(3): `sand` → f(7) (`og`): `o`,`og` ∉ dict → false; `s…` other words fail → f(3) = false
  - `cats` → f(4): `and` → f(7) cached false; `sand` ∉ at 4 → f(4) = false
- f(0) = **false** (f(7) computed once, reused)

## Boiler Plate Template
Existence of a partition into dictionary words — suffix state, try every first piece, memo tri-state:
```cpp
bool check(int ind, const string& s, unordered_set<string>& dict, vector<int>& dp) {
    if (ind == (int)s.size()) return true;          // empty suffix
    if (dp[ind] != -1) return dp[ind];
    bool ret = false;
    for (int j = ind; j < (int)s.size(); j++) {
        string word = s.substr(ind, j - ind + 1);
        if (dict.count(word)) ret = check(j + 1, s, dict, dp);
        if (ret) break;                             // existence → short-circuit
    }
    return dp[ind] = ret;
}
// wrapper: unordered_set<string> dict(wordDict.begin(), wordDict.end());
//          vector<int> dp(s.size(), -1); return check(0, s, dict, dp);

// bottom-up (no stack): dp[0] = true; for i in 1..n: for j in 0..i-1:
//   if (dp[j] && dict.count(s.substr(j, i - j))) { dp[i] = true; break; }  → dp[n]
```
