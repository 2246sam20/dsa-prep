# Best Time to Buy and Sell Stock — Easy
Problem Link: https://leetcode.com/problems/best-time-to-buy-and-sell-stock/
Solved Date: 2026-11-04
Pattern Tag: greedy / running-min
Time Spent: 15 min (focus time given by user; wall-clock 166 min was idle) · target 15 min · ✅ under

## SRS Tracking
- Stage: 4
- Review Date: 2026-12-19
- Last Rating: Strong
- Review Count: 2
- Graduated: No

---

# Real World Analogy
Shopping for a collectible across a week of price tags: you only remember the cheapest tag you've walked past. Each day you ask "if I sold here, how much would I make versus that cheapest tag?" and keep the best answer.

## Core Insight
For any sell day, the best buy day is the lowest price seen before it — so one pass tracking `min_price` and `best_profit` is enough.

## Approach
Walk the prices left to right. At each day, first compute profit if you sold today (`price - min_price`) and keep the max, then update `min_price` with today's price. Return the max profit (0 if prices only fall).

## Mental Model

╔══════════════════════════════════════════╦══════════════════════════════════════════════════════╗
║ Decision                                 ║ Why                                                  ║
╠══════════════════════════════════════════╬══════════════════════════════════════════════════════╣
║ Track only min price so far              ║ Best buy for any sell day = lowest earlier price     ║
║ Treat each day as the sell day           ║ Local best choice per day; global max = max of those ║
║ Compute profit BEFORE updating min       ║ Buy and sell on same day would be profit 0 anyway    ║
║ Init max profit = 0                      ║ "No transaction" is allowed when prices only fall    ║
╚══════════════════════════════════════════╩══════════════════════════════════════════════════════╝

## Pseudocode
```
if prices empty: return 0
min_price = prices[0]
best = 0
for i in 1..n-1:
  best = max(best, prices[i] - min_price)
  min_price = min(min_price, prices[i])
return best
```

## Complexity

### Time: O(n)

╔═══════════════════════╦════════════════╦══════════════════════════════════════════════╗
║ Component             ║ Cost           ║ Why                                          ║
╠═══════════════════════╬════════════════╬══════════════════════════════════════════════╣
║ Single loop           ║ O(n)           ║ Each price visited once, O(1) work per day   ║
║ Total                 ║ O(n)           ║ No nested loop, no sorting                   ║
╚═══════════════════════╩════════════════╩══════════════════════════════════════════════╝

### Space: O(1)

╔══════════════════╦══════════╦══════════════════════════════════════════════╗
║ Structure        ║ Size     ║ Why                                          ║
╠══════════════════╬══════════╬══════════════════════════════════════════════╣
║ min_price, best  ║ O(1)     ║ Two scalars plus the loop index              ║
╚══════════════════╩══════════╩══════════════════════════════════════════════╝

### Why Optimal
Every price must be read at least once to know the answer, so Ω(n) — this matches it.

╔══════════════════════╦══════════════╦════════════════════════════════════════════╗
║ Algorithm / Approach ║ Time         ║ Note                                       ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ This solution        ║ O(n)         ║ Running min + running max profit           ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ Brute force pairs    ║ O(n²)        ║ Try every (buy, sell) with buy < sell      ║
╚══════════════════════╩══════════════╩════════════════════════════════════════════╝

## Watch Out For
- Prices strictly decreasing → answer is 0, not negative (init best = 0).
- Single-element / empty array → return 0.
- Sell must come AFTER buy: `min_price` only ever holds earlier prices, which is why one pass works.
- Dry-run slip (2026-11-04): trace stopped before the day `min_price` drops (price 2 in the test below). That is the step that matters — always trace a case where the min moves.

## Dry Run
`prices = [3, 4, 6, 2, 5, 8]`, `min_price = 3`, `best = 0`

| i | price | price − min | best | min after |
|---|---|---|---|---|
| 1 | 4 | 1 | 1 | 3 |
| 2 | 6 | 3 | 3 | 3 |
| 3 | 2 | −1 | 3 | 2 |
| 4 | 5 | 3 | 3 | 2 |
| 5 | 8 | 6 | 6 | 2 |

Result 6 (buy 2, sell 8).

## Boiler Plate Template
Single pass with a "best prior value" carried forward — same skeleton for any "max of (current − best earlier)" problem.

```cpp
int maxProfit(vector<int>& prices) {
    if (prices.empty()) return 0;
    int minPrice = prices[0];   // best buy candidate seen so far
    int best = 0;               // best profit so far (0 = no trade)
    for (size_t i = 1; i < prices.size(); i++) {
        best = max(best, prices[i] - minPrice);  // sell today
        minPrice = min(minPrice, prices[i]);     // update buy candidate
    }
    return best;
}
```
