
---

# Largest Rectangle in Histogram — Hard
Problem Link: https://leetcode.com/problems/largest-rectangle-in-histogram/
Solved Date: 2026-11-19
Pattern Tag: monotonic-stack / prev-next-smaller-boundaries
Time Spent: 55 min — wall-clock approx · target 45 min · ⚠️ over

## SRS Tracking
- Stage: 2
- Review Date: 2026-11-30
- Last Rating: Strong
- Review Count: 1
- Graduated: No

---

# Real World Analogy
- A skyline of buildings: each building asks "how far can I stretch a billboard at MY height, left and right,
  before a shorter building blocks the view?" The tallest billboard over all buildings wins.

## Recognition
- Recognition cue: "largest rectangle ... contiguous bars ... each bar has width 1" — a rectangle's height is
  capped by its SHORTEST bar, so every bar is a candidate limiting height.
- Confusable with: sliding window / two pointers (also a contiguous range) — ruled out because the limiting
  value is a min that jumps, so there is no valid-window shrink rule. Also Trapping Rain Water (same bars) —
  water depends on the MAX on each side, this depends on the nearest SHORTER bar on each side.

## Core Insight
Fix each bar as the shortest bar of the rectangle: it stretches until the nearest strictly shorter bar on each
side, so area = height[i] × (ns[i] − ps[i] − 1).

## Approach
For every bar find the index of the nearest shorter bar on the left (`ps`, default -1) and on the right
(`ns`, default n) using a monotonic stack. The rectangle with bar `i` as its limiting height spans
everything strictly between those two blockers. Take the max area over all bars.

## Mental Model

╔══════════════════════════════════════════╦══════════════════════════════════════════════════════╗
║ Decision                                 ║ Why                                                  ║
╠══════════════════════════════════════════╬══════════════════════════════════════════════════════╣
║ Treat every bar as the limiting height   ║ Optimal rectangle's height equals its shortest bar   ║
║ Need nearest SHORTER (not greater) bar   ║ A taller bar can sit inside; only a shorter one cuts ║
║ Stack of indices, pop while top > cur    ║ Popped bar's right blocker is the current index      ║
║ Defaults ps=-1, ns=n                     ║ No blocker means it reaches the array edge           ║
║ Blockers are EXCLUDED: width = ns-ps-1   ║ Bars at ps and ns are shorter, not in the rectangle  ║
║ Strict `>` in both passes                ║ Equal bars extend each other; area still correct     ║
╚══════════════════════════════════════════╩══════════════════════════════════════════════════════╝

## Pseudocode
```
ps[i] = -1, ns[i] = n for all i
left → right with stack of indices:
  while stack not empty and h[top] > h[i]:
      ns[top] = i ; pop
  push i
reset stack
right → left:
  while stack not empty and h[top] > h[i]:
      ps[top] = i ; pop
  push i
max_area = max over i of h[i] * (ns[i] - ps[i] - 1)
```

## Complexity

### Time: O(n)

╔═══════════════════════╦════════════════╦══════════════════════════════════════════════╗
║ Component             ║ Cost           ║ Why                                          ║
╠═══════════════════════╬════════════════╬══════════════════════════════════════════════╣
║ Compute ns            ║ O(n)           ║ Each index pushed once, popped at most once  ║
║ Compute ps            ║ O(n)           ║ Same amortized argument, other direction     ║
║ Area per bar          ║ O(n)           ║ O(1) arithmetic per bar                      ║
║ Total                 ║ O(n)           ║ Inner while is amortized, not O(n) per bar   ║
╚═══════════════════════╩════════════════╩══════════════════════════════════════════════╝

### Space: O(n)

╔══════════════════╦══════════╦══════════════════════════════════════════════╗
║ Structure        ║ Size     ║ Why                                          ║
╠══════════════════╬══════════╬══════════════════════════════════════════════╣
║ ps, ns arrays    ║ O(n)     ║ One int per bar each                         ║
║ stack            ║ O(n)     ║ Worst case strictly increasing heights       ║
╚══════════════════╩══════════╩══════════════════════════════════════════════╝

### Why Optimal
Every bar must be looked at at least once, so Ω(n); the stack solution matches it.

╔══════════════════════╦══════════════╦════════════════════════════════════════════╗
║ Algorithm / Approach ║ Time         ║ Note                                       ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ This solution        ║ O(n)         ║ Two passes, ps/ns arrays                   ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ Single-pass stack    ║ O(n)         ║ Compute area at pop time, sentinel 0 at end║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ Expand per bar       ║ O(n²)        ║ Scan left/right for every bar              ║
╚══════════════════════╩══════════════╩════════════════════════════════════════════╝

## Watch Out For
- Width is `ns - ps - 1`: the blockers are outside the rectangle (cost 3 correction rounds this session).
- Need nearest SHORTER bar, not "next greater" — check with `[2,1,5,2,6,3]`, bar 5 is blocked by 2, not 6.
- Defaults: no left blocker → -1, no right blocker → n.
- Strict `>` while popping; remaining stack after pass 1 must be cleared before pass 2 (`st = {}`).
- Single bar / strictly increasing / all-equal arrays: [x] → x, [2,2] → 4.

## Dry Run
heights = [2,1,5,2,6,3]
ps = [-1,-1,1,1,3,3], ns = [1,6,3,6,5,6]
width = ns-ps-1 = [1,6,1,4,1,2]
area  = [2,6,5,8,6,6] → max = 8 (bar `2` at index 3, spanning indices 2..5)

## Boiler Plate Template
Nearest-shorter boundaries on both sides (two passes). Reusable for any "bar is the min/limiting value of a
range" problem, e.g. Sum of Subarray Minimums, Maximal Rectangle (per-row histogram).

```cpp
int n = h.size();
vector<int> ps(n, -1), ns(n, n);
stack<int> st;                                   // indices
for (int i = 0; i < n; i++) {                    // next shorter on the right
    while (!st.empty() && h[st.top()] > h[i]) { ns[st.top()] = i; st.pop(); }
    st.push(i);
}
st = {};
for (int i = n - 1; i >= 0; i--) {               // next shorter on the left
    while (!st.empty() && h[st.top()] > h[i]) { ps[st.top()] = i; st.pop(); }
    st.push(i);
}
int best = 0;
for (int i = 0; i < n; i++)
    best = max(best, h[i] * (ns[i] - ps[i] - 1));  // blockers excluded
```
