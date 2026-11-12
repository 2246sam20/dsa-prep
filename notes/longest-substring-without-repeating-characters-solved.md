# Longest Substring Without Repeating Characters — Medium
Problem Link: https://leetcode.com/problems/longest-substring-without-repeating-characters/
Solved Date: 2026-10-14
Pattern Tag: sliding-window / variable-window
Time Spent: 15 min — self-reported focus time (wall-clock 42 min, power cut) · target 30 min · ✅ under

## SRS Tracking
- Stage: 4
- Review Date: 2026-11-26
- Last Rating: Strong
- Review Count: 4
- Graduated: No

---

# Real World Analogy
- A camera panning across a line of people: widen the frame to the right to take in a new face; if a face repeats, narrow from the left until the duplicate leaves the frame.

## Core Insight
Contiguous substring + a validity condition ("all chars distinct") → grow the window on the right, shrink from the left only while it is invalid, and track the best valid length.

## Approach
Keep a char→count map of the window. Add `s[end]`; while the window is invalid (`map.size() != window length`, i.e. some char has count > 1), remove `s[start]` (erase at 0) and advance `start`. After each step the window is valid — record its length.

## Mental Model

╔══════════════════════════════════════════╦══════════════════════════════════════════════════════╗
║ Decision                                 ║ Why                                                  ║
╠══════════════════════════════════════════╬══════════════════════════════════════════════════════╣
║ Sliding window (not brute force)         ║ Substring is contiguous; shrinking restores validity ║
║ Freq map (not set)                       ║ Must know WHEN a duplicate has fully left the window ║
║ Validity: map.size() == end-start+1      ║ Distinct keys == length ⇔ no char has count > 1      ║
║ Erase key when count hits 0              ║ Keeps size() meaning "distinct chars in window"      ║
║ `while`, not `if`, for shrinking         ║ May need several removals (e.g. "abba" style)        ║
║ Record max AFTER shrinking               ║ Only valid windows count                             ║
╚══════════════════════════════════════════╩══════════════════════════════════════════════════════╝

## Pseudocode
```
start = 0, best = 0, map = {}
for end in 0..n-1:
    map[s[end]]++
    while map.size() != end - start + 1:      # duplicate inside window
        map[s[start]]--
        if map[s[start]] == 0: erase s[start]
        start++
    best = max(best, end - start + 1)
return best
```

## Complexity

### Time: O(n)

╔═══════════════════════╦════════════════╦══════════════════════════════════════════════╗
║ Component             ║ Cost           ║ Why                                          ║
╠═══════════════════════╬════════════════╬══════════════════════════════════════════════╣
║ `end` loop            ║ O(n)           ║ Each char added exactly once                 ║
║ `start` shrink        ║ O(n) total     ║ start only moves forward; each char removed  ║
║                       ║                ║ AT MOST once (≤ 2n ops overall)              ║
║ Map add/erase         ║ O(1)           ║ Hash ops                                     ║
║ Total                 ║ O(n)           ║ Inner while does not make it O(n²)           ║
╚═══════════════════════╩════════════════╩══════════════════════════════════════════════╝

### Space: O(min(n, σ))

╔══════════════════╦══════════════╦══════════════════════════════════════════════╗
║ Structure        ║ Size         ║ Why                                          ║
╠══════════════════╬══════════════╬══════════════════════════════════════════════╣
║ freq map         ║ O(min(n, σ)) ║ Window holds distinct chars only; σ = alphabet║
║                  ║              ║ size (128 for ASCII) → O(1) in practice      ║
╚══════════════════╩══════════════╩══════════════════════════════════════════════╝

### Why Optimal
Must read every char at least once → Ω(n); this does exactly that.

╔══════════════════════╦══════════════╦════════════════════════════════════════════╗
║ Algorithm / Approach ║ Time         ║ Note                                       ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ This solution        ║ O(n)         ║ Freq map + shrink while invalid            ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ Last-seen index jump ║ O(n)         ║ map[c]=idx; start=max(start, last+1) —     ║
║                      ║              ║ no inner loop                              ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ Brute force          ║ O(n²)–O(n³)  ║ Check every substring                      ║
╚══════════════════════╩══════════════╩════════════════════════════════════════════╝

## Watch Out For
- Say complexity precisely: each element added once, removed AT MOST once (not "at least"); space is O(min(n, σ)), O(1) for ASCII.
- Ask constraints: input size n, empty allowed?, ASCII vs Unicode, return length or the substring?
- Edge cases to NAME and trace aloud: empty → 0 · single char → 1 · all same → 1 (shrinks every step) · all unique → n (never shrinks) · repeat far from window start (`abba`) — start must never move backward · substring ≠ subsequence (`pwwkew` → 3 not 4).

## Dry Run
`abcabcbb` (valid ⇔ map.size() == end-start+1):
- end 0–2: a, ab, abc all valid → max 3
- end 3 'a': {a2,b1,c1} size 3≠4 → drop s[0] → start 1 (bca)
- end 4 'b': drop s[1] → start 2 (cab)
- end 5 'c': drop s[2] → start 3 (abc)
- end 6 'b': drop a (erase), still invalid, drop b → start 5 (cb)
- end 7 'b': drop c (erase), still invalid, drop b → start 7 (b)
- Result 3 ✓

## Boiler Plate Template
Variable window with freq map — expand right, shrink left while invalid:

```cpp
int start = 0, best = 0;
unordered_map<char,int> dic;
for (int end = 0; end < (int)s.size(); end++) {
    dic[s[end]]++;                                   // expand
    while (dic.size() != end - start + 1) {          // invalid: duplicate present
        if (--dic[s[start]] == 0) dic.erase(s[start]);
        start++;                                     // shrink
    }
    best = max(best, end - start + 1);
}
return best;
```
