---

# Longest Repeating Character Replacement — Medium
Problem Link: https://leetcode.com/problems/longest-repeating-character-replacement/ (HelloInterview: https://www.hellointerview.com/learn/code/sliding-window/longest-repeating-character-replacement)
Solved Date: 2026-11-08
Pattern Tag: sliding-window / non-shrinking-window-max-freq
Time Spent: 33 min — wall-clock approx · target 30 min · ⚠️ over

## SRS Tracking
- Stage: 4
- Review Date: 2026-12-13
- Last Rating: Strong
- Review Count: 2
- Graduated: No

---

# Real World Analogy
- A paint crew with a budget of k repaints, sliding along a fence: the best stretch to unify is
  the one where the most common colour already covers most boards — everything else must be
  repainted, and you can afford at most k of those.

## Core Insight
A window can be made all one letter iff `window_size - max_freq <= k` (everything that is not the
most frequent letter gets replaced). Since we only want the LONGEST window, the window never needs
to shrink — only slide — and a stale (too-high) `max_f` can never produce a false longer answer.

## Approach
Expand `end` each step, bump its count, and raise `max_f` if that letter's count beats it. If the
window is invalid (`size - max_f > k`), drop the left char and move `start` once (window slides at
constant size). Answer = largest window size seen.

## Mental Model

╔══════════════════════════════════════════╦══════════════════════════════════════════════════════╗
║ Decision                                 ║ Why                                                  ║
╠══════════════════════════════════════════╬══════════════════════════════════════════════════════╣
║ Valid iff size - max_f <= k              ║ Non-majority letters are the ones to replace; need   ║
║                                          ║ at most k of them                                    ║
║ `if`, not `while`, for the shrink        ║ Window only needs to slide; it never has to get      ║
║                                          ║ smaller than the best size seen so far               ║
║ Never decrease max_f on shrink           ║ Stale max_f is >= true max. It only blocks growth;   ║
║                                          ║ the window grows only when a real count beats it,    ║
║                                          ║ i.e. when a genuinely longer valid window exists     ║
║ Freq array of 26                         ║ Uppercase letters only → O(1) space, no map needed   ║
╚══════════════════════════════════════════╩══════════════════════════════════════════════════════╝

## Pseudocode
```
start = 0, max_f = 0, max_len = 0, cnt[26] = 0
for end in 0..n-1:
    cnt[s[end]]++
    max_f = max(max_f, cnt[s[end]])
    if (end - start + 1) - max_f > k:
        cnt[s[start]]--
        start++
    max_len = max(max_len, end - start + 1)
return max_len
```

## Complexity

### Time: O(n)

╔═══════════════════════╦════════════════╦══════════════════════════════════════════════╗
║ Component             ║ Cost           ║ Why                                          ║
╠═══════════════════════╬════════════════╬══════════════════════════════════════════════╣
║ end loop              ║ O(n)           ║ One iteration per character                  ║
║ start moves           ║ O(n)           ║ At most one step per iteration, never back   ║
║ Per-iteration work    ║ O(1)           ║ Array update + max, no rescan of the 26      ║
║ Total                 ║ O(n)           ║                                              ║
╚═══════════════════════╩════════════════╩══════════════════════════════════════════════╝

### Space: O(1)

╔══════════════════╦══════════╦══════════════════════════════════════════════╗
║ Structure        ║ Size     ║ Why                                          ║
╠══════════════════╬══════════╬══════════════════════════════════════════════╣
║ cnt[26]          ║ O(1)     ║ Fixed alphabet, independent of n             ║
╚══════════════════╩══════════╩══════════════════════════════════════════════╝

### Why Optimal
Every character must be read at least once, so O(n) is the floor.

╔══════════════════════╦══════════════╦════════════════════════════════════════════╗
║ Algorithm / Approach ║ Time         ║ Note                                       ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ This solution        ║ O(n)         ║ Slide at constant size, stale max_f is safe ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ Shrink with while +  ║ O(26·n)      ║ Also correct; recompute max_f after every   ║
║ recompute max_f      ║              ║ removal. Simpler to justify, slightly slower║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ Brute force          ║ O(n³)        ║ All substrings × frequency count each       ║
╚══════════════════════╩══════════════╩════════════════════════════════════════════╝

## Watch Out For
- Do NOT decrement/recompute `max_f` in the non-shrinking version — that is the whole trick. Be
  able to defend it: stale max_f is only ever too high, so it can't create a false longer answer.
- `if` vs `while`: with `if`, the window may stay "invalid" in terms of the true max_f; that is
  fine because `max_len` only grows when a real new max appears. Don't mix this reasoning with
  the `while`-shrink version (there, recompute max_f every time).
- Window size is `end - start + 1`.
- Dry-run slips seen in session: indexing (`end=5`, not `end=6`, for the 6-char window) and
  `max_len` must keep the earlier best (5), not be overwritten by the current window size.

## Dry Run
s = "BBABCCDD", k = 2
```
end=0 B   win=B        size1 max_f1  ok     max_len=1
end=1 B   win=BB       size2 max_f2  ok     max_len=2
end=2 A   win=BBA      size3 max_f2  3-2=1  max_len=3
end=3 B   win=BBAB     size4 max_f3  4-3=1  max_len=4
end=4 C   win=BBABC    size5 max_f3  5-3=2  max_len=5
end=5 C   size6 max_f3 → 6-3=3>2 → slide: drop B, start=1   (size 5)  max_len=5
end=6 D   size6 → invalid → slide: drop B, start=2           (size 5)  max_len=5
end=7 D   size6 → invalid → slide: drop A, start=3           (size 5)  max_len=5
return 5
```
(Session trace used the `while` + recompute version; same answer, 5.)

## Boiler Plate Template
Variable window, "longest window with at most k fixes" (non-shrinking, slide-only):

```cpp
int characterReplacement(string s, int k) {
    int start = 0, max_f = 0, max_len = 0;
    int cnt[26] = {0};
    for (int end = 0; end < (int)s.size(); end++) {
        cnt[s[end] - 'A']++;
        max_f = max(max_f, cnt[s[end] - 'A']);          // never decreased
        if ((end - start + 1) - max_f > k) {            // invalid → slide by one
            cnt[s[start] - 'A']--;
            start++;
        }
        max_len = max(max_len, end - start + 1);
    }
    return max_len;
}
```
