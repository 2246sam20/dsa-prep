---

# Daily Temperatures — Medium
Problem Link: https://leetcode.com/problems/daily-temperatures/
Solved Date: 2026-08-11
Pattern Tag: monotonic-stack
Time Spent: 5 min — wall-clock approx · target 30 min · ✅ under

## SRS Tracking
- Stage: 5
- Review Date: 2026-12-04
- Last Rating: Strong
- Review Count: 2
- Graduated: No

---

# Real World Analogy
- A line of people waiting to be told "someone taller is coming." Each person keeps
  waiting on the stack until a taller person walks up — that newcomer resolves everyone
  shorter still standing in line, in one sweep.

## Core Insight
Keep a stack of *unresolved* days (indices) whose warmer day hasn't arrived yet; the moment
a hotter day appears it resolves every colder day still on the stack — each day is pushed
once and popped once, so the O(n²) suffix rescan collapses to O(n).

## Approach
Walk left to right holding a monotonic-decreasing stack of indices. For each day `i`, while
the current temp beats the temp at the stack's top, pop that index and record its wait as
`i - top`. Then push `i`. Whatever is left on the stack at the end never found a warmer day
and stays `0`.

## Mental Model

╔══════════════════════════════════════════╦══════════════════════════════════════════════════════╗
║ Decision                                 ║ Why                                                  ║
╠══════════════════════════════════════════╬══════════════════════════════════════════════════════╣
║ Stack stores INDICES, not temps          ║ Answer is a distance (i - top); need the index       ║
║ Monotonic DECREASING stack               ║ Looking for next GREATER (warmer) element            ║
║ `while` pop, not `if`                    ║ One hot day can resolve many stacked colder days     ║
║ Strict `>` in the pop condition          ║ Equal temperature is not "warmer"                    ║
║ Leftovers stay 0                         ║ ans pre-filled 0; unresolved days never assigned     ║
╚══════════════════════════════════════════╩══════════════════════════════════════════════════════╝

## Pseudocode
```
ans = array of n zeros
stack = empty        # holds indices
for i in 0..n-1:
    while stack not empty and temps[i] > temps[stack.top]:
        top = stack.pop
        ans[top] = i - top
    stack.push(i)
return ans
```

## Complexity

### Time: O(n)

╔═══════════════════════╦════════════════╦══════════════════════════════════════════════╗
║ Component             ║ Cost           ║ Why                                          ║
╠═══════════════════════╬════════════════╬══════════════════════════════════════════════╣
║ Outer for loop        ║ O(n)           ║ Visit each index once                        ║
║ Inner while (pops)    ║ O(n) amortized ║ Each index pushed once, popped at most once  ║
║ Total                 ║ O(n)           ║ 2n index operations overall                  ║
╚═══════════════════════╩════════════════╩══════════════════════════════════════════════╝

### Space: O(n)

╔══════════════════╦══════════╦══════════════════════════════════════════════╗
║ Structure        ║ Size     ║ Why                                          ║
╠══════════════════╬══════════╬══════════════════════════════════════════════╣
║ Stack            ║ O(n)     ║ Strictly-decreasing input never pops → all n ║
║ ans (output)     ║ O(n)     ║ Required output, not counted as extra        ║
╚══════════════════╩══════════╩══════════════════════════════════════════════╝

### Why Optimal
You must read all n temperatures at least once, and each is pushed/popped a constant number
of times — a single amortized-linear pass, which can't be beaten.

╔══════════════════════╦══════════════╦════════════════════════════════════════════╗
║ Algorithm / Approach ║ Time         ║ Note                                       ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ This solution        ║ O(n)         ║ Monotonic stack, one pass                  ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ Brute force          ║ O(n²)        ║ Rescan suffix for each day — wasted work   ║
╚══════════════════════╩══════════════╩════════════════════════════════════════════╝

## Watch Out For
- Store **indices** on the stack, not temperatures — the answer is a distance.
- Pop condition is strict `>` — an equal-or-cooler day must not resolve the top.
- Use `while`, not `if` — a single hot day can pop several stacked colder days.
- Indices left on the stack at the end keep their pre-filled `0` (no warmer day ahead).

## Dry Run
```
temps = [73, 74, 75, 71, 69, 72, 76, 73]   (stack holds indices)
i=0 (73): push            stack=[0]
i=1 (74): 74>73 pop0 ans[0]=1;            stack=[1]
i=2 (75): 75>74 pop1 ans[1]=1;            stack=[2]
i=3 (71): 71>75? no       stack=[2,3]
i=4 (69): 69>71? no       stack=[2,3,4]
i=5 (72): 72>69 pop4 ans[4]=1; 72>71 pop3 ans[3]=2; 72>75? no  stack=[2,5]
i=6 (76): 76>72 pop5 ans[5]=1; 76>75 pop2 ans[2]=4; empty      stack=[6]
i=7 (73): 73>76? no       stack=[6,7]
end: indices 6,7 unresolved → stay 0
ans = [1, 1, 4, 2, 1, 1, 0, 0]
```

## Boiler Plate Template
Monotonic decreasing stack — "next greater element" family. For Daily Temperatures the
result is the *distance* `i - idx`; for classic Next Greater Element it's the *value* at `i`.

```cpp
vector<int> nextWarmer(vector<int>& temps) {
    int n = temps.size();
    vector<int> ans(n, 0);        // default: no warmer day
    stack<int> st;                // holds INDICES, monotonic decreasing by temp
    for (int i = 0; i < n; i++) {
        while (!st.empty() && temps[i] > temps[st.top()]) {
            int top = st.top(); st.pop();
            ans[top] = i - top;   // distance to next warmer (value: temps[i])
        }
        st.push(i);
    }
    return ans;
}
```
