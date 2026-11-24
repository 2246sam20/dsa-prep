
---

# Trapping Rain Water — Hard
Problem Link: https://leetcode.com/problems/trapping-rain-water/
Solved Date: 2026-11-19
Pattern Tag: two-pointer / running-max-smaller-side
Time Spent: 50 min — self-reported focus time (wall-clock spanned overnight) · target 45 min · ⚠️ over

## SRS Tracking
- Stage: 2
- Review Date: 2026-11-26
- Last Rating: Strong
- Review Count: 1
- Graduated: No

---

# Real World Analogy
- Two people walk inward along a ridge line, each remembering the tallest point they have passed. Whoever stands
  on the lower of the two "tallest seen" peaks knows the water at their feet: the dam on the other side is at
  least as tall, so only their own side's peak limits it. They record that water and step inward.

## Recognition
- Recognition cue: "compute how much water it can trap after raining" over an array of bar heights.
- Confusable with: monotonic stack (also solves it, layer by layer) and prefix/suffix max arrays (same
  formula, O(n) extra space). Both are valid; the two-pointer version wins because water at a bar needs only
  the SMALLER side max, so the larger side's exact value is never needed.

## Core Insight
`water[i] = min(maxLeft, maxRight) - height[i]`, and the larger side's exact max doesn't matter once you know it is
at least the smaller one. So settle whichever side currently has the smaller running max.

## Approach
Keep `l`, `r` at both ends with running maxes `lmax`, `rmax`. Whichever running max is smaller is the limiting
side: its current bar's water is `thatMax - height`, add it and move that pointer inward. Repeat until the
pointers meet.

## Mental Model

╔══════════════════════════════════════════╦══════════════════════════════════════════════════════╗
║ Decision                                 ║ Why                                                  ║
╠══════════════════════════════════════════╬══════════════════════════════════════════════════════╣
║ water = min(maxL, maxR) - h              ║ Water level is capped by the shorter wall            ║
║ Track running max from each end          ║ Replaces the precomputed prefix/suffix arrays        ║
║ Process the side with the smaller max    ║ Other side is guaranteed ≥ it, so min = this side    ║
║ Update max BEFORE computing water        ║ Keeps water ≥ 0 (current bar can raise the max)      ║
║ Tie goes to the else branch (right side) ║ lmax == rmax: either side is valid to settle         ║
╚══════════════════════════════════════════╩══════════════════════════════════════════════════════╝

## Pseudocode
```
l = 0, r = n-1, lmax = 0, rmax = 0, total = 0
while l < r:
    lmax = max(lmax, h[l])
    rmax = max(rmax, h[r])
    if lmax < rmax:
        total += lmax - h[l]; l++
    else:
        total += rmax - h[r]; r--
return total
```

## Complexity

### Time: O(n)

╔═══════════════════════╦════════════════╦══════════════════════════════════════════════╗
║ Component             ║ Cost           ║ Why                                          ║
╠═══════════════════════╬════════════════╬══════════════════════════════════════════════╣
║ Single loop           ║ n-1 iterations ║ Each iteration moves exactly one pointer in  ║
║ Per iteration         ║ O(1)           ║ Two max() calls, one add                     ║
║ Total                 ║ O(n)           ║ Every index is settled once                  ║
╚═══════════════════════╩════════════════╩══════════════════════════════════════════════╝

### Space: O(1)

╔══════════════════╦══════════╦══════════════════════════════════════════════╗
║ Structure        ║ Size     ║ Why                                          ║
╠══════════════════╬══════════╬══════════════════════════════════════════════╣
║ l, r, lmax, rmax, total ║ O(1) ║ Scalars only                              ║
╚══════════════════╩══════════╩══════════════════════════════════════════════╝

### Why Optimal
Every bar must be examined at least once, so Ω(n) time; the pointers make that one pass with no extra storage.

╔══════════════════════╦══════════════╦════════════════════════════════════════════╗
║ Algorithm / Approach ║ Time         ║ Note                                       ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ This solution        ║ O(n) / O(1)  ║ Two pointers + running maxes               ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ Prefix/suffix arrays ║ O(n) / O(n)  ║ Precompute maxLeft[], maxRight[]           ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ Monotonic stack      ║ O(n) / O(n)  ║ Fill water layer by layer on pop           ║
╚══════════════════════╩══════════════╩════════════════════════════════════════════╝

## Watch Out For
- "Greater" must mean TALLEST on that side, not NEAREST greater. Nearest NGE/PGE undercounts:
  `[5,1,3,2,4]` at index 3 gives min(3,4)-2 = 1 instead of min(5,4)-2 = 2.
- Update `lmax`/`rmax` before adding water so the term never goes negative.
- Compare the running maxes, not the heights at `l` and `r`.
- Loop `l < r` is enough: the meeting bar holds 0 water.
- n < 3 returns 0 naturally.

## Dry Run
`[5,1,3,2,4]`, expected 6 (bar1: 3, bar2: 1, bar3: 2):
- l=0,r=4: lmax=5, rmax=4 → else: total += 4-4 = 0, r=3
- l=0,r=3: lmax=5, rmax=4 → else: total += 4-2 = 2, r=2
- l=0,r=2: lmax=5, rmax=4 → else: total += 4-3 = 1, r=1
- l=0,r=1: lmax=5, rmax=4 → else: total += 4-1 = 3, r=0 → stop, total = 6

Session notes: started with precomputed "NGE/PGE" arrays (nearest-vs-tallest ambiguity, clarified when
asked). Needed two hints to reach the smaller-side insight; the second used a concrete example. Wrote the
final code unprompted, correct on first submit. Complexity answers correct on first try.

## Boiler Plate Template
Settle whichever side has the smaller running extreme; the other side is guaranteed to bound it:

```cpp
int l = 0, r = n - 1, lmax = 0, rmax = 0, total = 0;
while (l < r) {
    lmax = max(lmax, height[l]);
    rmax = max(rmax, height[r]);
    if (lmax < rmax) { total += lmax - height[l]; l++; }
    else             { total += rmax - height[r]; r--; }
}
return total;
```
