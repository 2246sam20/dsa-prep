---

# Container With Most Water — Medium
Problem Link: https://leetcode.com/problems/container-with-most-water/
Solved Date: 2026-07-25
Pattern Tag: two-pointer / opposite-ends
Time Spent: 16 min — wall-clock approx · target 30 min · ✅ under

## SRS Tracking
- Stage: 5
- Review Date: 2026-12-12
- Last Rating: Strong
- Review Count: 5
- Graduated: No

---

# Real World Analogy
Two people hold a rope between two walls to catch rainwater. Widest gap gives the most width, but water spills over the shorter wall. To ever hold more, replace the shorter wall — the taller one is never your problem.

## Core Insight
Area is capped by the shorter wall, so from the widest pair inward, only moving the shorter wall can ever increase the area.

## Approach
Start two pointers at both ends (max width). Compute area = min(heights) × width. Move the pointer at the shorter wall inward, since keeping it can never beat the current best. Repeat until pointers meet, tracking the max.

## Mental Model

╔══════════════════════════════════════════╦══════════════════════════════════════════════════════╗
║ Decision                                 ║ Why                                                  ║
╠══════════════════════════════════════════╬══════════════════════════════════════════════════════╣
║ Start pointers at both ends              ║ Widest container first — width can only shrink       ║
║ Move the SHORTER wall inward             ║ Shorter wall caps area; moving taller can't help     ║
║ Equal heights → move either              ║ Both capped equally; symmetric choice                ║
║ Loop while l < r                         ║ Meeting pointers = zero width = no container         ║
╚══════════════════════════════════════════╩══════════════════════════════════════════════════════╝

## Pseudocode
```
l = 0, r = n-1, ans = 0
while l < r:
    area = min(height[l], height[r]) * (r - l)
    ans = max(ans, area)
    if height[l] < height[r]: l++
    else: r--
return ans
```

## Complexity

### Time: O(n)

╔═══════════════════════╦════════════════╦══════════════════════════════════════════════╗
║ Component             ║ Cost           ║ Why                                          ║
╠═══════════════════════╬════════════════╬══════════════════════════════════════════════╣
║ Pointer sweep         ║ O(n)           ║ Each iteration moves one pointer inward      ║
║ Total                 ║ O(n)           ║ Pointers cross after n-1 steps               ║
╚═══════════════════════╩════════════════╩══════════════════════════════════════════════╝

### Space: O(1)

╔══════════════════╦══════════╦══════════════════════════════════════════════╗
║ Structure        ║ Size     ║ Why                                          ║
╠══════════════════╬══════════╬══════════════════════════════════════════════╣
║ l, r, ans        ║ O(1)     ║ Constant scalars only                        ║
╚══════════════════╩══════════╩══════════════════════════════════════════════╝

### Why Optimal
Every line must be examined at least once, so O(n) is the lower bound; the two-pointer sweep hits it.

╔══════════════════════╦══════════════╦════════════════════════════════════════════╗
║ Algorithm / Approach ║ Time         ║ Note                                       ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ This solution        ║ O(n)         ║ Two pointers, single pass                  ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ Brute force          ║ O(n²)        ║ Every pair (i, j)                          ║
╚══════════════════════╩══════════════╩════════════════════════════════════════════╝

## Watch Out For
- Move the SHORTER wall, not the taller (common mistake).
- Use strict `while (l < r)` — equal pointers hold no water.
- `min` the heights before multiplying by width.
- Pass the vector by `const&` to avoid copying.

## Dry Run
heights = [3,4,1,2,2,4,1,3,2]
- l0 r8: min(3,2)*8 = 16 → max 16, move r (r=7)
- l0 r7: min(3,3)*7 = 21 → max 21, equal → move r (r=6)
- l0 r6: min(3,1)*6 = 6, move r (r=5)
- l0 r5: min(3,4)*5 = 15, move l (l=1)
- l1 r5: min(4,4)*4 = 16, equal → move r (r=4)
- l1 r4: min(4,2)*3 = 6, move r (r=3)
- l1 r3: min(4,2)*2 = 4, move r (r=2)
- l1 r2: min(4,1)*1 = 4, move r (r=1)
- l == r → stop. Answer = 21 (idx 0 & 7).

## Boiler Plate Template
Opposite-ends two pointer: start at both ends, shrink the side that limits the objective.

```cpp
int twoPointerOppositeEnds(const vector<int>& a) {
    int l = 0, r = (int)a.size() - 1, best = 0;
    while (l < r) {
        best = max(best, /* value from a[l], a[r], (r - l) */);
        if (a[l] < a[r]) l++;   // advance the limiting side
        else r--;
    }
    return best;
}
```
