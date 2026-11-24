# Decode Ways — Medium
Problem Link: https://leetcode.com/problems/decode-ways/
Solved Date: 2026-10-22
Pattern Tag: dp-1d / count-ways-last-piece
Time Spent: 55 min — wall-clock approx · target 30 min · ⚠️ over

## SRS Tracking
- Stage: 4
- Review Date: 2026-12-09
- Last Rating: Strong
- Review Count: 3
- Graduated: No

---

# Real World Analogy
Climbing stairs where a step is 1 or 2 — except a step of 1 is only allowed onto a "non-zero" stair, and a step of 2 only if the two stairs together read 10–26.

## Core Insight
Count partitions by the **last piece**: it is either one digit (1–9) or two digits (10–26), so `f(i) = [s[i]≠'0']·f(i-1) + [s[i-1..i] ∈ 10..26]·f(i-2)` — each term gated by its own validity check.

## Approach
Define `f(i)` = ways to decode the prefix ending at index `i`. The last piece is one digit (needs non-zero) or two digits (needs 10–26); add the counts of the shorter prefixes. Memoize on `i` since `f(i)` is recomputed from both `f(i+1)` and `f(i+2)`.

## Mental Model

╔══════════════════════════════════════════╦══════════════════════════════════════════════════════╗
║ Decision                                 ║ Why                                                  ║
╠══════════════════════════════════════════╬══════════════════════════════════════════════════════╣
║ State = prefix length/end index          ║ Only the last piece matters; the rest is a subproblem ║
║ take_one gated by s[i] != '0'            ║ '0' alone maps to no letter                          ║
║ take_two gated by 10 <= num <= 26        ║ Rejects "0x" (leading zero) and 27+                  ║
║ f(-1) = 1                                ║ Empty prefix = exactly one way, so "10" → f(-1)=1    ║
║ f(0) = (s[0] != '0')                     ║ Single char: 1 way unless it is '0'                  ║
║ Memoize on index                         ║ Two parents reach each state → exponential otherwise ║
╚══════════════════════════════════════════╩══════════════════════════════════════════════════════╝

## Pseudocode
```
f(i):
  if i < 0: return 1                  // empty prefix
  if i == 0: return s[0] != '0'
  if memo[i] cached: return it
  one = 0; two = 0
  if s[i] != '0': one = f(i-1)
  num = int(s[i-1..i])
  if 10 <= num <= 26: two = f(i-2)
  return memo[i] = one + two
answer = 0 if s empty or s[0]=='0' else f(n-1)
```

## Complexity

### Time: O(n)

╔═══════════════════════╦════════════════╦══════════════════════════════════════════════╗
║ Component             ║ Cost           ║ Why                                          ║
╠═══════════════════════╬════════════════╬══════════════════════════════════════════════╣
║ States                ║ O(n)           ║ one per index                                ║
║ Work per state        ║ O(1)           ║ two lookups + 2-char parse (fixed length)    ║
║ Total                 ║ O(n)           ║ each state computed once, then cached        ║
╚═══════════════════════╩════════════════╩══════════════════════════════════════════════╝

### Space: O(n)

╔══════════════════╦══════════╦══════════════════════════════════════════════╗
║ Structure        ║ Size     ║ Why                                          ║
╠══════════════════╬══════════╬══════════════════════════════════════════════╣
║ memo array       ║ O(n)     ║ one int per index                            ║
║ recursion stack  ║ O(n)     ║ f(n-1) → f(0) goes n deep (missed in session) ║
╚══════════════════╩══════════╩══════════════════════════════════════════════╝

### Why Optimal
Must read every digit → Ω(n) time; space drops to O(1) with bottom-up since f(i) needs only f(i-1), f(i-2).

╔══════════════════════╦══════════════╦════════════════════════════════════════════╗
║ Algorithm / Approach ║ Time         ║ Note                                       ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ This solution (memo) ║ O(n) / O(n)  ║ recursion stack + array                    ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ Plain recursion      ║ O(2^n)       ║ Fibonacci-style overlapping subproblems    ║
║ Bottom-up, 2 vars    ║ O(n) / O(1)  ║ rolling prev1/prev2                        ║
╚══════════════════════╩══════════════╩════════════════════════════════════════════╝

## Watch Out For
- Gate **each** term separately: `'0'` kills take_one, `"0x"`/27+ kills take_two (the miss this session).
- `f(-1) = 1` is needed because a valid 2-digit piece at i=1 reaches index -1; a fixed constant for `f(1)` is wrong (depends on digits).
- `s[i] != '0'` — compare to the **char** `'0'`, not int 0.
- Leading zero → whole answer 0 (`"06"`, `"0"`); `"100"` → 0, `"10"` → 1, `"27"` → 1, `"226"` → 3.
- Don't forget the recursion stack in space analysis.

## Dry Run
`s = "226"`, call f(2):
- f(2): s[2]='6' ≠ '0' → one = f(1); "26" valid → two = f(0)
  - f(1): s[1]='2' → one = f(0) = 1; "22" valid → two = f(-1) = 1 → 2
  - f(0) = 1
- f(2) = 2 + 1 = **3**

`s = "10"`, f(1): s[1]='0' → one = 0; "10" valid → two = f(-1) = 1 → **1**.

## Boiler Plate Template
Count ways where the last piece is one of a few allowed shapes, each with a validity gate:
```cpp
int f(int i, const string& s, vector<int>& memo) {
    if (i < 0) return 1;                       // empty prefix
    if (i == 0) return s[0] != '0';
    if (memo[i] != -1) return memo[i];
    int one = 0, two = 0;
    if (s[i] != '0') one = f(i - 1, s, memo);  // last piece: 1 char
    int num = (s[i - 1] - '0') * 10 + (s[i] - '0');
    if (num >= 10 && num <= 26) two = f(i - 2, s, memo);  // last piece: 2 chars
    return memo[i] = one + two;
}
// bottom-up O(1) space: prev2 = 1, prev1 = (s[0] != '0'); roll forward with same two gates
```
