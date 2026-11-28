# Gas Station — Medium
Problem Link: https://leetcode.com/problems/gas-station/
Solved Date: 2026-11-28
Pattern Tag: greedy / reset-start-on-negative-run
Time Spent: 40 min — self-reported focus · target 30 min · ⚠️ over

## SRS Tracking
- Stage: 1
- Review Date: 2026-11-29
- Last Rating: —
- Review Count: 0
- Graduated: No

---

# Real World Analogy
- A road trip on a loop: if you leave town A and run dry after town C, starting at B (with no spare fuel from A→B) can only do worse. Skip straight past C.

## Recognition
- Recognition cue: "return the starting gas station's index if you can travel around the circuit once" — pick one start on a circular route where a running balance never goes negative.
- Confusable with: Kadane (also resets a running sum) — here the answer is a **start index for a full loop**, not the best segment value, so a global `total` feasibility check is needed.

## Core Insight
If a run from `start` fails at `i`, every station in `start..i` also fails as a start, because you reached each with ≥ 0 spare fuel and a fresh start has exactly 0.

## Approach
Walk once, keeping a running tank and a never-reset total of `gas - cost`. When the tank goes negative, move the start to the next station and empty the tank. At the end, return the start if the total is not negative, else -1.

## Mental Model

╔══════════════════════════════════════════╦══════════════════════════════════════════════════════╗
║ Decision                                 ║ Why                                                  ║
╠══════════════════════════════════════════╬══════════════════════════════════════════════════════╣
║ Tank < 0 at i → start = i+1              ║ Every start in start..i arrives at i with less/equal ║
║ Reset tank, never reset total            ║ Tank tests one candidate; total tests feasibility    ║
║ No wrap-around walk                      ║ Failed blocks bottom out at their end (proof below)  ║
║ total >= 0 → return start                ║ Lowest point of the wrap equals total                ║
╚══════════════════════════════════════════╩══════════════════════════════════════════════════════╝

**Wrap-around proof:** `0..start-1` is made of failed blocks. Each block's running net is ≥ 0 until its last station, then negative. So the lowest point of the wrapped part is at its very end, where the real car's tank equals `total`.

## Pseudocode
```
start = 0, fuel = 0, total = 0
for i in 0..n-1
  diff = gas[i] - cost[i]
  total += diff, fuel += diff
  if fuel < 0
    start = i + 1, fuel = 0
return total >= 0 ? start : -1
```

## Complexity

### Time: O(n)

╔═══════════════════════╦════════════════╦══════════════════════════════════════════════╗
║ Component             ║ Cost           ║ Why                                          ║
╠═══════════════════════╬════════════════╬══════════════════════════════════════════════╣
║ Single pass           ║ O(n)           ║ Each station visited once, O(1) work         ║
║ Total                 ║ O(n)           ║ No wrap-around re-walk                       ║
╚═══════════════════════╩════════════════╩══════════════════════════════════════════════╝

### Space: O(1)

╔══════════════════╦══════════╦══════════════════════════════════════════════╗
║ Structure        ║ Size     ║ Why                                          ║
╠══════════════════╬══════════╬══════════════════════════════════════════════╣
║ start/fuel/total ║ O(1)     ║ Three integers                               ║
╚══════════════════╩══════════╩══════════════════════════════════════════════╝

### Why Optimal
Every gas and cost value can change the answer, so all n must be read.

╔══════════════════════╦══════════════╦════════════════════════════════════════════╗
║ Algorithm / Approach ║ Time         ║ Note                                       ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ This solution        ║ O(n)         ║ Greedy skip of failed blocks               ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ Brute force          ║ O(n²)        ║ Simulate every start; too slow at n = 10⁵  ║
╚══════════════════════╩══════════════╩════════════════════════════════════════════╝

## Watch Out For
- `fuel < 0`, not `<= 0` — arriving with exactly 0 is fine.
- `fuel` resets, `total` does not.
- `start` can reach `n` only if the last station fails, and then `total < 0`.
- Restart at `i+1`, not `i` — starting at `i` fails immediately.

## Dry Run
`gas = [5,2,0,3,3]`, `cost = [1,5,5,1,1]`

| i | diff | total | fuel | start |
|---|---|---|---|---|
| 0 | +4 | 4 | 4 | 0 |
| 1 | −3 | 1 | 1 | 0 |
| 2 | −5 | −4 | −4 → 0 | 3 |
| 3 | +2 | −2 | 2 | 3 |
| 4 | +2 | 0 | 4 | 3 |

`total = 0 ≥ 0` → return **3**.

## Boiler Plate Template
```cpp
// Circular route: find the start from which the running balance never goes negative
int start = 0, run = 0, total = 0;
for (int i = 0; i < n; i++) {
    int d = gain[i] - loss[i];
    total += d;
    run += d;
    if (run < 0) {          // every start in [start..i] fails
        start = i + 1;
        run = 0;
    }
}
return total >= 0 ? start : -1;
```
