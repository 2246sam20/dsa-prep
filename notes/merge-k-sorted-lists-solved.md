# Merge K Sorted Lists — Hard
Problem Link: https://leetcode.com/problems/merge-k-sorted-lists/ (HelloInterview: https://www.hellointerview.com/learn/code/heap/merge-k-sorted-lists)
Solved Date: 2026-11-20
Pattern Tag: heap / k-way-merge
Time Spent: 24 min — wall-clock approx · target 45 min · ✅ under

## SRS Tracking
- Stage: 2
- Review Date: 2026-11-23
- Last Rating: —
- Review Count: 0
- Graduated: No

---

# Real World Analogy
- A referee at a finish line with k sorted lanes of runners: only the front runner of each lane can be next, so compare just those k, send the fastest through, then bring the next runner from that same lane forward.

## Recognition
- Recognition cue: "Given k linked lists, each sorted in ascending order ... merge the input lists into one sorted linked list" — k sorted sources, and the next output is always one of the k current fronts.
- Confusable with: (a) sort-everything, which ignores that each list is already sorted (O(N log N)); (b) merging two lists at a time in sequence, which looks cheap but re-walks the growing accumulated list every time (O(nk²)). The ruling-out detail: only k candidates for "next" at any moment, so a size-k structure beats re-scanning.

## Core Insight
The next node of the output is always the smallest of the k current list heads, so keep exactly those k heads in a min-heap; pop one, push its successor.

## Approach
Push the head of every non-empty list into a min-heap ordered by value. Repeatedly pop the smallest node, append it to the output, and push that node's `next` if it exists. When the heap empties, everything is merged.

## Mental Model

╔══════════════════════════════════════════╦══════════════════════════════════════════════════════╗
║ Decision                                 ║ Why                                                  ║
╠══════════════════════════════════════════╬══════════════════════════════════════════════════════╣
║ Heap holds one node per list             ║ Only the front of each list can be the next output   ║
║ Min-heap on node->val                    ║ Smallest front goes out first                        ║
║ Push popped node's next                  ║ Replaces that list's front; heap stays size <= k     ║
║ Skip null heads on init                  ║ Empty lists contribute nothing                       ║
║ Relink existing nodes with a dummy head  ║ No allocation of output nodes; head case handled     ║
╚══════════════════════════════════════════╩══════════════════════════════════════════════════════╝

## Pseudocode
```
minHeap of ListNode* ordered by val
for each head in lists:
    if head: push head
dummy = new node; tail = dummy
while heap not empty:
    cur = pop smallest
    if cur.next: push cur.next
    tail.next = cur; tail = cur
return dummy.next
```

## Complexity

### Time: O(N log k), N = total nodes = n·k

╔═══════════════════════╦════════════════╦══════════════════════════════════════════════╗
║ Component             ║ Cost           ║ Why                                          ║
╠═══════════════════════╬════════════════╬══════════════════════════════════════════════╣
║ Initial k pushes      ║ O(k log k)     ║ One head per list                            ║
║ N pops + ≤N pushes    ║ O(N log k)     ║ Each node enters and leaves once; heap ≤ k   ║
║ Total                 ║ O(N log k)     ║ Log factor is log k (heap size), not log N   ║
╚═══════════════════════╩════════════════╩══════════════════════════════════════════════╝

### Space: O(k)

╔══════════════════╦══════════╦══════════════════════════════════════════════╗
║ Structure        ║ Size     ║ Why                                          ║
╠══════════════════╬══════════╬══════════════════════════════════════════════╣
║ Min-heap         ║ O(k)     ║ At most one node per list at any time        ║
║ Output list      ║ O(1) new ║ Existing nodes are relinked, not copied      ║
╚══════════════════╩══════════╩══════════════════════════════════════════════╝

### Why Optimal
A comparison-based k-way merge of N elements needs Ω(N log k) comparisons, so this matches the lower bound in time.

╔══════════════════════╦══════════════╦════════════════════════════════════════════╗
║ Algorithm / Approach ║ Time         ║ Note                                       ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ This solution        ║ O(N log k)   ║ Min-heap of k heads, O(k) space            ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ Divide and conquer   ║ O(N log k)   ║ Pairwise merge in rounds; O(1) extra space ║
║ (pairwise rounds)    ║              ║ if done iteratively                        ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ Sequential merge     ║ O(N·k)       ║ i-th merge costs n(i+1); sum = O(nk²)      ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ Collect all + sort   ║ O(N log N)   ║ Ignores sortedness; O(N) space             ║
╚══════════════════════╩══════════════╩════════════════════════════════════════════╝

## Watch Out For
- Sequential-merge cost (slip in this session): there are k-1 merges (not n-1) and the i-th merge costs n(i+1) because the accumulated list has n·i nodes. Sum is O(nk²), not O(kn).
- Comparator direction: `a->val > b->val` gives a MIN-heap in `priority_queue`.
- Guard null heads before pushing; `lists` may be empty or contain empty lists (returns nullptr).
- Push `cur->next` BEFORE or after relinking is safe; `cur->next` is untouched by `tail->next = cur`. The final node's `next` is already null.
- Prefer a stack dummy (`ListNode dummy(0)`) over `new ListNode(-1)` — the heap-allocated dummy leaked.
- `lists.size()` is `size_t`; use a range-for to avoid int/size_t comparison.

## Dry Run
Input `[[1,4,5],[1,3,4],[2,6]]` (A, B, C)

| Pop | Push | Heap after | Output |
|---|---|---|---|
| (init) | 1A, 1B, 2C | {1,1,2} | — |
| 1 (A) | 4A | {1,2,4} | 1 |
| 1 (B) | 3B | {2,3,4} | 1→1 |
| 2 (C) | 6C | {3,4,6} | →2 |
| 3 (B) | 4B | {4,4,6} | →3 |
| 4 (A) | 5A | {4,5,6} | →4 |
| 4 (B) | — | {5,6} | →4 |
| 5 (A) | — | {6} | →5 |
| 6 (C) | — | {} | →6 |

Answer: `1→1→2→3→4→4→5→6`.

## Boiler Plate Template
Min-heap of list heads for "merge k sorted sources" (node-pointer variant):

```cpp
ListNode* mergeKLists(vector<ListNode*>& lists) {
    auto cmp = [](ListNode* a, ListNode* b) { return a->val > b->val; };  // min-heap on val
    priority_queue<ListNode*, vector<ListNode*>, decltype(cmp)> pq(cmp);
    for (ListNode* head : lists)
        if (head) pq.push(head);                  // seed with every non-empty head
    ListNode dummy(0);
    ListNode* tail = &dummy;
    while (!pq.empty()) {
        ListNode* cur = pq.top(); pq.pop();       // smallest current front
        if (cur->next) pq.push(cur->next);        // replace it with its successor
        tail->next = cur;                         // relink, no copy
        tail = cur;
    }
    return dummy.next;
}
```
