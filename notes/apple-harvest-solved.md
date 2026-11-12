---

# Apple Harvest (Koko Eating Bananas) — Medium
Problem Link: https://leetcode.com/problems/koko-eating-bananas/
Solved Date: 2026-08-14
Pattern Tag: binary-search / search-on-answer
Time Spent: 13 min — wall-clock approx · target 30 min · ✅ under

## SRS Tracking
- Stage: 5
- Review Date: 2026-12-04
- Last Rating: Strong
- Review Count: 2
- Graduated: No

---

# Real World Analogy
Turning a single volume knob: crank the harvest rate up and hours drop, crank it down
and hours climb. You're hunting the *quietest* setting (slowest rate) that still finishes
the playlist before the deadline `h`.

## Core Insight
Don't binary-search the array — **binary-search the answer** (the rate). Total hours is a
*monotonically decreasing* function of rate, so "does rate R finish in ≤ h hours?" is a
clean yes/no predicate you can bisect on.

## Approach
Each tree costs `ceil(apples_i / R)` hours; total = the sum. As R rises the total falls, so
valid rates form a suffix `[R*, max]`. Binary-search `[1, max(apples)]` for the leftmost R
whose total ≤ h: on valid shrink right, on invalid move left, return `low`.

## Mental Model

╔══════════════════════════════════════════╦══════════════════════════════════════════════════════╗
║ Decision                                 ║ Why                                                  ║
╠══════════════════════════════════════════╬══════════════════════════════════════════════════════╣
║ Search the rate, not the array           ║ Answer is a value in a range, not an index           ║
║ low=1, high=max(apples)                  ║ rate=max ⇒ every tree = 1 hr ⇒ total=n; assumes h≥n  ║
║ predicate: sum(ceil(a/R)) ≤ h            ║ monotonic in R ⇒ bisectable                          ║
║ valid → high=m-1, invalid → low=m+1      ║ "find leftmost true" template                        ║
║ return low                               ║ low lands on the boundary (first valid rate)         ║
╚══════════════════════════════════════════╩══════════════════════════════════════════════════════╝

## Pseudocode
```
isValid(apples, R, h):
    hours = sum over trees of ceil(apples_i / R)      # integer: (a + R - 1) / R
    return hours <= h

low = 1
high = max(apples)
while low <= high:
    m = low + (high - low)/2
    if isValid(apples, m, h):   high = m - 1          # m works, try slower
    else:                       low  = m + 1          # too slow, speed up
return low
```

## Complexity

### Time: O(n log M)   (M = max apples on any tree)

╔═══════════════════════╦════════════════╦══════════════════════════════════════════════╗
║ Component             ║ Cost           ║ Why                                          ║
╠═══════════════════════╬════════════════╬══════════════════════════════════════════════╣
║ isValid scan          ║ O(n)           ║ one pass summing ceil over n trees           ║
║ binary search         ║ O(log M)       ║ rate space [1, max] halves each step         ║
║ Total                 ║ O(n log M)     ║ predicate run once per bisection step        ║
╚═══════════════════════╩════════════════╩══════════════════════════════════════════════╝

### Space: O(1)

╔══════════════════╦══════════╦══════════════════════════════════════════════╗
║ Structure        ║ Size     ║ Why                                          ║
╠══════════════════╬══════════╬══════════════════════════════════════════════╣
║ counters         ║ O(1)     ║ low/high/mid/hours only                      ║
╚══════════════════╩══════════╩══════════════════════════════════════════════╝
(Pass the array by `const&`, not by value, or each isValid call copies O(n).)

### Why Optimal
Can't beat O(n log M): you must read all n trees to score any rate, and bisection is the
minimum number of predicate evaluations to isolate the boundary in a range of size M.

╔══════════════════════╦══════════════╦════════════════════════════════════════════╗
║ Algorithm / Approach ║ Time         ║ Note                                       ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ This (bisect rate)   ║ O(n log M)   ║ optimal                                    ║
║ Linear scan of rates ║ O(n·M)       ║ test every rate 1..max — too slow          ║
╚══════════════════════╩══════════════╩════════════════════════════════════════════╝

## Watch Out For
- **ceil precision:** prefer integer `(a + R - 1) / R` over `ceil(1.0*a/R)` — floating
  division can round wrong at large values and give a bad hour count.
- **Pass by `const vector<int>&`**, not by value — by-value copies the array every predicate call.
- **`return low`, not `high`** — `high` ends one below the boundary (last invalid rate).
- **Overflow:** `sum(ceil)` can exceed int if n and apples are large — use `long long` for hours.
- Implicitly assumes `h ≥ n`; if `h < n` there's no valid rate (each tree needs ≥1 hour).

## Dry Run
`apples=[3,6,7,11], h=8`  →  answer 4
```
low=1, high=11
 m=6 → 1+1+2+2 = 6 ≤ 8 ✓  high=5
 m=3 → 1+2+3+4 = 10 > 8 ✗  low=4
 m=4 → 1+2+2+3 = 8 ≤ 8 ✓  high=3
 low(4) > high(3) → return low = 4
```

## Boiler Plate Template — Binary Search on the Answer
```cpp
// Minimize a value X such that feasible(X) is true, where feasible is
// MONOTONIC (false...false,true...true) over the search range.
bool feasible(const vector<int>& a, long long X, long long budget) {
    long long cost = 0;
    for (int v : a) cost += (v + X - 1) / X;   // integer ceil(v / X)
    return cost <= budget;
}

int minFeasible(const vector<int>& a, long long budget) {
    int low = 1, high = *max_element(a.begin(), a.end());
    while (low <= high) {
        int m = low + (high - low) / 2;
        if (feasible(a, m, budget)) high = m - 1;   // works → try smaller
        else                        low  = m + 1;   // fails → go bigger
    }
    return low;   // leftmost X where feasible(X) == true
}
```
