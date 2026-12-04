# Maximum Profit in Job Scheduling — Medium
Problem Link: https://leetcode.com/problems/maximum-profit-in-job-scheduling/ (HelloInterview: https://www.hellointerview.com/learn/code/dynamic-programming/maximum-profit-in-job-scheduling)
Solved Date: 2026-11-05
Pattern Tag: dp-2d / take-skip-prev-index-sorted-intervals
Time Spent: 27 min — wall-clock approx · target 30 min · ✅ under

## SRS Tracking
- Stage: 3
- Review Date: 2026-12-09
- Last Rating: Strong
- Review Count: 3
- Graduated: No

---

# Real World Analogy
A freelancer with a calendar of gig offers, each with a start day, end day and pay. Going through offers in date order, you either accept (only if your last accepted gig is already over) or pass. The best plan from here depends only on *which gig you last accepted* and *which offer you're looking at*.

## Core Insight
Greedy (max profit first, or earliest start first) can lose to a combination of smaller jobs, so decide per job: take or skip. State = `(prev taken job, current job)`; a job is takeable iff `end[prev] <= start[cur]`. Jobs must be in a consistent order (sorted) for "prev" to mean the last chosen.

## Approach
Pair up `(start, end, profit)` and sort by start. `f(prev, ind)`: if `ind == n` return 0. Take = `profit[ind] + f(ind, ind+1)` if `prev == -1` or `end[prev] <= start[ind]`; skip = `f(prev, ind+1)`. Return max, memoized on `(prev+1, ind)`.

## Mental Model

╔══════════════════════════════════════════╦══════════════════════════════════════════════════════╗
║ Decision                                 ║ Why                                                  ║
╠══════════════════════════════════════════╬══════════════════════════════════════════════════════╣
║ Reject greedy (max profit / earliest)    ║ Counterexample: two small non-overlapping jobs beat one big overlapping one ║
║ State (prev, ind)                        ║ Gate for the next job depends only on the last taken job's end ║
║ Take only if end[prev] <= start[ind]     ║ Touching endpoints (end == start) are compatible     ║
║ Skip keeps prev unchanged                ║ Not taking a job doesn't change the last taken job   ║
║ Sort jobs (by start OR end) first        ║ Non-overlapping set has same order by start and end; unsorted input breaks the gate ║
║ Sort the 3 arrays TOGETHER (triples)     ║ Sorting one array detaches start/end/profit          ║
║ Memo index prev+1                        ║ Shifts prev=-1 ("none taken") to row 0               ║
╚══════════════════════════════════════════╩══════════════════════════════════════════════════════╝

## Pseudocode
```
jobs = zip(start, end, profit); sort by start
f(prev, ind):
  if ind == n: return 0
  if memo[prev+1][ind] cached: return it
  take = 0
  if prev == -1 or jobs[prev].end <= jobs[ind].start:
    take = jobs[ind].profit + f(ind, ind+1)
  skip = f(prev, ind+1)
  return memo[prev+1][ind] = max(take, skip)
answer = f(-1, 0)
```

## Complexity

### Time: O(n²)

╔═══════════════════════╦════════════════╦══════════════════════════════════════════════╗
║ Component             ║ Cost           ║ Why                                          ║
╠═══════════════════════╬════════════════╬══════════════════════════════════════════════╣
║ Sort                  ║ O(n log n)     ║ std::sort on triples (omitted in first answer, dominated) ║
║ States                ║ O(n²)          ║ prev ∈ [-1, n-1] × ind ∈ [0, n]              ║
║ Work per state        ║ O(1)           ║ one compare, two recursive calls (memoized)  ║
║ Total                 ║ O(n²)          ║ n² states × O(1); sort is dominated          ║
╚═══════════════════════╩════════════════╩══════════════════════════════════════════════╝

### Space: O(n²)

╔══════════════════╦══════════╦══════════════════════════════════════════════╗
║ Structure        ║ Size     ║ Why                                          ║
╠══════════════════╬══════════╬══════════════════════════════════════════════╣
║ memo table       ║ O(n²)    ║ n × n ints                                   ║
║ recursion stack  ║ O(n)     ║ ind advances by 1 each call → depth ≤ n      ║
║ jobs copy        ║ O(n)     ║ sorted triples                               ║
╚══════════════════╩══════════╩══════════════════════════════════════════════╝

### Why Optimal
NOT optimal — the (prev, ind) state is redundant: the best profit from `ind` onward is independent of which job came before once the next compatible job is found. Collapsing `prev` gives O(n log n).

╔══════════════════════╦══════════════╦════════════════════════════════════════════╗
║ Algorithm / Approach ║ Time         ║ Note                                       ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ This solution        ║ O(n²) / O(n²)║ memo on (prev, ind)                        ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ 1D dp over sorted jobs + binary search for next compatible job ║ O(n log n) / O(n) ║ NOT yet solved — the interview-expected answer ║
║ Plain recursion      ║ O(2^n)       ║ take/skip without memo                     ║
╚══════════════════════╩══════════════╩════════════════════════════════════════════╝

## Watch Out For
- **Do not assume sorted input.** First submission assumed sorted-by-end; `starts=[6,1], ends=[10,4], profits=[100,20]` returned 100 instead of 120. Sort first.
- Sort the three arrays as triples, not independently.
- `end[prev] <= start[ind]` — touching endpoints are allowed (6–10 then 10–12 in the example).
- Skip must keep `prev` unchanged; take sets `prev = ind`.
- Memo row is `prev+1` (prev = -1 → row 0); bounds are safe because `prev < ind < n`.
- Don't forget the sort in the complexity answer (it was omitted first time).
- O(n²) states is likely too slow for LeetCode-scale n (5·10⁴) — know the O(n log n) version.

## Dry Run
Example `starts=[1,3,6,10] ends=[4,5,10,12] profits=[20,20,100,70]` (already sorted by start; A,B,C,D):
- f(-1,0): take A = 20 + f(0,1); skip = f(-1,1)
- f(0,1): B starts 3 < end[A]=4 → can't take; skip → f(0,2)
- f(0,2): C starts 6 ≥ 4 → take = 100 + f(2,3); skip = f(0,3)
- f(2,3): D starts 10 ≥ end[C]=10 → take = 70 + f(3,4) = 70
- f(0,2) = 170 (vs skip path), f(-1,0) = **190** ✔
Unsorted trap: `[6,10,100]` then `[1,4,20]` — without sort, job 2 can never follow job 1 → 100 (wrong); sorted → 120.

## Boiler Plate Template
Take/skip over sorted intervals with last-taken index (C++17):
```cpp
int n = start.size();
vector<vector<int>> jobs(n, vector<int>(3));
for (int i = 0; i < n; i++) jobs[i] = {start[i], end[i], profit[i]};
sort(jobs.begin(), jobs.end(), [](auto& a, auto& b){ return a[0] < b[0]; });

vector<vector<int>> dp(n, vector<int>(n, -1));
function<int(int,int)> find = [&](int prev, int ind) {
    if (ind == n) return 0;
    if (dp[prev + 1][ind] != -1) return dp[prev + 1][ind];
    int take = 0;
    if (prev == -1 || jobs[prev][1] <= jobs[ind][0])
        take = jobs[ind][2] + find(ind, ind + 1);
    int notTake = find(prev, ind + 1);
    return dp[prev + 1][ind] = max(take, notTake);
};
return find(-1, 0);
```
