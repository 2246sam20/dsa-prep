---

# Maximum Points You Can Obtain from Cards — Medium
Problem Link: https://leetcode.com/problems/maximum-points-you-can-obtain-from-cards/
Solved Date: 2026-08-02
Pattern Tag: sliding-window
Time Spent: 21 min — wall-clock approx · target 30 min · ✅ under

## SRS Tracking
- Stage: 4
- Review Date: 2026-11-13
- Last Rating: Strong
- Review Count: 2
- Graduated: No

---

# Real World Analogy
- Picking snacks from both ends of a shared platter: you can only grab from the left edge or
  the right edge, k grabs total. Whatever you *don't* grab is one untouched contiguous run in
  the middle — so choosing what to take = choosing where that leftover run sits.

## Core Insight
The k cards you take are always some prefix + some suffix; equivalently, the cards you leave
form ONE contiguous block. So slide the split point: take `i` from the left and `k-i` from the
right for every `i` in `[0..k]`, and keep the max.

## Approach
Prime the window as "all k from the left" (leftsum). Then, one card at a time, give a card back
to the left end and take one more from the right end — this walks through every left/right split
in O(k). Track the running max of `leftsum + rightsum`.

## Mental Model

╔══════════════════════════════════════════╦══════════════════════════════════════════════════════╗
║ Decision                                 ║ Why                                                  ║
╠══════════════════════════════════════════╬══════════════════════════════════════════════════════╣
║ Take k from left first as baseline       ║ One end of the spectrum of splits; easy to prime     ║
║ Then shrink left / grow right by 1        ║ Each step is the next valid split, i from k-1 down   ║
║ leftsum -= cards[k-i-1]                   ║ Removes the current rightmost card of the LEFT block ║
║ rightsum += cards[n-i-1]                  ║ Adds the next card in from the RIGHT end             ║
║ Complement view (alt): min window n-k     ║ Same problem: total - min contiguous run of size n-k ║
╚══════════════════════════════════════════╩══════════════════════════════════════════════════════╝

## Pseudocode
```
leftsum = sum(cards[0..k-1])          // take all k from left
maxans  = leftsum
rightsum = 0
for i in 0..k-1:
    leftsum  -= cards[k-i-1]          // give back one from left end
    rightsum += cards[n-i-1]          // take one more from right end
    maxans = max(maxans, leftsum + rightsum)
return maxans
```

## Complexity

### Time: O(k)

╔═══════════════════════╦════════════════╦══════════════════════════════════════════════╗
║ Component             ║ Cost           ║ Why                                          ║
╠═══════════════════════╬════════════════╬══════════════════════════════════════════════╣
║ Prime left window     ║ O(k)           ║ Sum first k cards                            ║
║ Slide split point     ║ O(k)           ║ k iterations, O(1) each                      ║
║ Total                 ║ O(k)           ║ k + k → O(k); n never iterated (k ≤ n)       ║
╚═══════════════════════╩════════════════╩══════════════════════════════════════════════╝

### Space: O(1)

╔══════════════════╦══════════╦══════════════════════════════════════════════╗
║ Structure        ║ Size     ║ Why                                          ║
╠══════════════════╬══════════╬══════════════════════════════════════════════╣
║ scalar counters  ║ O(1)     ║ leftsum, rightsum, maxans — no growing DS    ║
╚══════════════════╩══════════╩══════════════════════════════════════════════╝

### Why Optimal
You must read at least k cards to sum them, so O(k) is the lower bound — can't do better.

╔══════════════════════╦══════════════╦════════════════════════════════════════════╗
║ Algorithm / Approach ║ Time         ║ Note                                       ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ This solution        ║ O(k)         ║ Two-ends fixed window, in place            ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ Complement min window║ O(n)         ║ total - min contiguous run of size n-k     ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ Brute all splits     ║ O(k²)        ║ Re-sum each split from scratch             ║
╚══════════════════════╩══════════════╩════════════════════════════════════════════╝

## Watch Out For
- Opposite-end index math in one loop: `cards[k-i-1]` (rightmost of LEFT block being removed)
  vs `cards[n-i-1]` (next card from RIGHT). Easy off-by-one under pressure — re-derive with a
  tiny example.
- k == n: you take all cards. Both blocks eventually meet; the subtract-then-add still nets to
  the full total, so it's fine — but verify you never double count.
- LC constraints guarantee `1 ≤ cardPoints[i]` (all positive) and `1 ≤ k ≤ n`, so no empty
  array and no negatives — but the algorithm works with negatives too (it maximizes correctly).

## Dry Run
cards = [1,2,3,4,5,6,1], k=3, n=7
```
init : leftsum = 1+2+3 = 6            maxans = 6
i=0  : leftsum -= cards[2]=3 → 3      rightsum += cards[6]=1 → 1   sum=4    maxans=6
i=1  : leftsum -= cards[1]=2 → 1      rightsum += cards[5]=6 → 7   sum=8    maxans=8
i=2  : leftsum -= cards[0]=1 → 0      rightsum += cards[4]=5 → 12  sum=12   maxans=12
return 12
```

## Boiler Plate Template
Two-ends fixed window (prefix + suffix of combined size k):

```cpp
int maxScore(vector<int>& cards, int k) {
    int n = cards.size();
    int leftsum = 0, rightsum = 0;
    for (int i = 0; i < k; i++) leftsum += cards[i];   // prime: all k from left

    int maxans = leftsum;
    for (int i = 0; i < k; i++) {
        leftsum  -= cards[k - i - 1];                  // give back from left end
        rightsum += cards[n - i - 1];                  // take from right end
        maxans = max(maxans, leftsum + rightsum);
    }
    return maxans;
}
```
