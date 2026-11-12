---

# Linked List Cycle — Easy
Problem Link: https://leetcode.com/problems/linked-list-cycle/
Solved Date: 2026-08-11
Pattern Tag: two-pointer / fast-slow
Time Spent: 9 min — wall-clock approx · target 15 min · ✅ under

## SRS Tracking
- Stage: 5
- Review Date: 2026-12-11
- Last Rating: Strong
- Review Count: 3
- Graduated: No

---

# Real World Analogy
- Two runners on a track, one twice as fast. On a straight road the fast runner finishes and
  leaves (no cycle). On a circular track the fast runner keeps lapping and eventually catches
  the slow runner from behind — they stand on the same spot (cycle).

## Core Insight
If the list loops, a pointer moving 2 steps and one moving 1 step both get trapped in the
loop; the fast one gains exactly 1 node per step, so the gap shrinks to 0 and they must
collide. If the list ends, fast falls off to `null` first.

## Approach
Start slow and fast at head. Each step, slow moves 1 and fast moves 2. If fast (or fast.next)
hits `null`, the list terminated → no cycle. If slow and fast ever point to the same node,
they're circling the loop together → cycle.

## Mental Model

╔══════════════════════════════════════════╦══════════════════════════════════════════════════════╗
║ Decision                                 ║ Why                                                  ║
╠══════════════════════════════════════════╬══════════════════════════════════════════════════════╣
║ Guard `fast && fast->next`, in that order║ Short-circuit prevents null-deref on fast->next->next║
║ Compare slow==fast AFTER moving          ║ Both start at head; comparing first false-positives  ║
║ Gap closes by exactly 1 each step        ║ Can't skip past 0 → collision guaranteed if cyclic   ║
║ fast reaching null = the no-cycle exit   ║ A finite list lets the 2x pointer run off the end    ║
╚══════════════════════════════════════════╩══════════════════════════════════════════════════════╝

## Pseudocode
```
slow = head, fast = head
while fast and fast.next:
    slow = slow.next
    fast = fast.next.next
    if slow == fast: return true
return false
```

## Complexity

### Time: O(n)

╔═══════════════════════╦════════════════╦══════════════════════════════════════════════╗
║ Component             ║ Cost           ║ Why                                          ║
╠═══════════════════════╬════════════════╬══════════════════════════════════════════════╣
║ No-cycle path         ║ O(n)           ║ fast reaches end in ~n/2 steps               ║
║ Cycle path            ║ O(n)           ║ tail to loop + ≤1 lap; gap closes by 1/step  ║
║ Total                 ║ O(n)           ║ linear in node count                         ║
╚═══════════════════════╩════════════════╩══════════════════════════════════════════════╝

### Space: O(1)

╔══════════════════╦══════════╦══════════════════════════════════════════════╗
║ Structure        ║ Size     ║ Why                                          ║
╠══════════════════╬══════════╬══════════════════════════════════════════════╣
║ two pointers     ║ O(1)     ║ no auxiliary storage regardless of list size ║
╚══════════════════╩══════════╩══════════════════════════════════════════════╝

### Why Optimal
Detecting termination requires visiting nodes; Floyd's does it in one linear pass with
constant space, strictly beating the O(n)-space hash-set approach.

╔══════════════════════╦══════════════╦════════════════════════════════════════════╗
║ Algorithm / Approach ║ Time         ║ Note                                       ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ This solution        ║ O(n) / O(1)  ║ Floyd's tortoise & hare                    ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ Hash-set of seen     ║ O(n) / O(n)  ║ Same time, extra O(n) memory               ║
╚══════════════════════╩══════════════╩════════════════════════════════════════════╝

## Watch Out For
- Guard order `fast && fast->next` — must check `fast` first or you null-deref `fast->next->next`.
- Compare `slow == fast` **after** advancing, never before (both start at head).
- Don't confuse this with find-the-middle: fast reaching `null` here means *no cycle*, not "slow is at the middle."
- Empty list / single node with no cycle → loop guard false immediately → `false`.

## Dry Run
```
Cycle: 3 → 2 → 0 → 4 → (back to 2)
start: slow=3, fast=3
iter1: slow=2, fast=0     2==0? no
iter2: slow=0, fast=2     0==2? no      (fast: 0→4→2)
iter3: slow=4, fast=4     4==4? YES → true

No cycle: 1 → 2 → null
start: slow=1, fast=1
iter1: slow=2, fast=null  2==null? no
guard: fast==null → exit → false
```

## Boiler Plate Template
Floyd's cycle detection (tortoise & hare). Same skeleton finds the middle if you drop the
equality check and read `slow` after the loop.

```cpp
bool hasCycle(ListNode* head) {
    ListNode* slow = head;
    ListNode* fast = head;
    while (fast && fast->next) {
        slow = slow->next;
        fast = fast->next->next;
        if (slow == fast) return true;   // collided inside the loop
    }
    return false;                        // fast fell off the end → no cycle
}
```
