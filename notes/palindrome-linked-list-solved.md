---

# Palindrome Linked List — Easy
Problem Link: https://leetcode.com/problems/palindrome-linked-list/
Solved Date: 2026-10-19
Pattern Tag: linked-list / reverse-half
Time Spent: 24 min — wall-clock approx · target 15 min · ⚠️ over

## SRS Tracking
- Stage: 4
- Review Date: 2026-11-25
- Last Rating: Strong
- Review Count: 2
- Graduated: No

---

# Real World Analogy
- Two people read a word from both ends toward the middle. A singly linked list only lets you
  walk one way, so you flip the back half around first. Then both readers start at the ends
  and walk inward.

## Core Insight
A singly linked list can't be read backwards, so reverse its second half in place. Then
compare the two halves forward in O(1) extra space.

## Approach
Find the middle with slow/fast pointers. Reverse the list from the middle to the end in
place. Walk one pointer from the head and one from the reversed half's head, comparing values
until the reversed half runs out.

## Mental Model

╔══════════════════════════════════════════╦══════════════════════════════════════════════════════╗
║ Decision                                 ║ Why                                                  ║
╠══════════════════════════════════════════╬══════════════════════════════════════════════════════╣
║ Slow/fast, loop on fast && fast->next    ║ Slow lands on the middle (odd) or the first node of  ║
║                                          ║ the second half (even) — no special-casing           ║
╠══════════════════════════════════════════╬══════════════════════════════════════════════════════╣
║ Reverse from slow, not slow->next        ║ Odd: the middle node is shared by both lists and     ║
║                                          ║ compares equal to itself. Even: exact halves         ║
╠══════════════════════════════════════════╬══════════════════════════════════════════════════════╣
║ Loop on t2 (reversed half)               ║ The reversed half is never longer than the first     ║
║                                          ║ half, so t2 hitting null ends the compare            ║
╠══════════════════════════════════════════╬══════════════════════════════════════════════════════╣
║ Reverse in place                         ║ Gives O(1) space; the cost is mutating the input     ║
╚══════════════════════════════════════════╩══════════════════════════════════════════════════════╝

## Pseudocode
```
if head null or single node → true
slow = fast = head
while fast and fast.next
  slow = slow.next
  fast = fast.next.next
prev = null
while slow                     # reverse slow → end
  nxt = slow.next
  slow.next = prev
  prev = slow
  slow = nxt
t1 = head, t2 = prev
while t2
  if t1.val != t2.val → false
  t1 = t1.next, t2 = t2.next
true
```

## Complexity

### Time: O(n)

╔═══════════════════════╦════════════════╦══════════════════════════════════════════════╗
║ Component             ║ Cost           ║ Why                                          ║
╠═══════════════════════╬════════════════╬══════════════════════════════════════════════╣
║ Find middle           ║ O(n/2)         ║ Slow moves n/2 steps while fast moves n      ║
║ Reverse second half   ║ O(n/2)         ║ One pass over about n/2 nodes                ║
║ Compare halves        ║ O(n/2)         ║ t2 walks about n/2 nodes                     ║
║ Total                 ║ O(n)           ║ 1.5n steps, constant dropped                 ║
╚═══════════════════════╩════════════════╩══════════════════════════════════════════════╝

### Space: O(1)

╔══════════════════╦══════════╦══════════════════════════════════════════════╗
║ Structure        ║ Size     ║ Why                                          ║
╠══════════════════╬══════════╬══════════════════════════════════════════════╣
║ slow/fast/prev/  ║ O(1)     ║ A fixed number of pointers; reversal is in   ║
║ nxt/t1/t2        ║          ║ place, no recursion, no copy                 ║
╚══════════════════╩══════════╩══════════════════════════════════════════════╝

### Why Optimal
Every node must be read at least once, so O(n) time is a lower bound. O(1) space is the
minimum possible.

╔══════════════════════╦══════════════╦════════════════════════════════════════════╗
║ Algorithm / Approach ║ Time         ║ Note                                       ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ This solution        ║ O(n) / O(1)  ║ Reverse second half in place; mutates list ║
╠══════════════════════╬══════════════╬════════════════════════════════════════════╣
║ Copy to vector,      ║ O(n) / O(n)  ║ Simple and non-mutating, but O(n) space    ║
║ compare with reverse ║              ║                                            ║
╚══════════════════════╩══════════════╩════════════════════════════════════════════╝

## Watch Out For
- The code mutates the input list; the second half stays reversed. Say so, or re-reverse
  before returning.
- Reverse from `slow`, not `slow->next`. Starting at `slow` is what makes odd and even
  lengths work with no special case.
- Odd length: the middle node ends up in both lists, so the comparison on it is trivially
  equal. That is fine.
- Dry-run slip (2026-10-19): the reversed half is `5→4→3`, not `5→4`. It keeps the shared
  middle node.
- Empty or single-node list is a palindrome. The guard returns true early.

## Dry Run
`5→4→3→4→5`
1. slow/fast: slow=5,fast=5 → slow=4,fast=3 → slow=3,fast=5 (fast.next null) → stop, slow=3.
2. Reverse from slow: `3→4→5` becomes `5→4→3→null`. The first list now reads `5→4→3→null`.
3. Compare: t1=5,t2=5 ✓ → 4,4 ✓ → 3,3 ✓ → t2 null → true.

`1→2→2→1`
1. slow=1,fast=1 → slow=2,fast=2(3rd) → slow=2(3rd),fast=null → stop.
2. Reverse from 3rd node: `2→1` becomes `1→2`.
3. Compare: 1,1 ✓ → 2,2 ✓ → t2 null → true.

## Boiler Plate Template
Find the middle, then reverse the second half in place. This is the shared core of Palindrome
Linked List and Reorder List.

```cpp
// middle: slow lands on mid (odd) / first node of 2nd half (even)
ListNode *slow = head, *fast = head;
while (fast && fast->next) {
    slow = slow->next;
    fast = fast->next->next;
}
// reverse from slow to the end; prev = new head of the reversed half
ListNode* prev = nullptr;
while (slow) {
    ListNode* nxt = slow->next;
    slow->next = prev;
    prev = slow;
    slow = nxt;
}
// compare (palindrome): loop on the reversed half
ListNode *t1 = head, *t2 = prev;
while (t2) {
    if (t1->val != t2->val) return false;
    t1 = t1->next;
    t2 = t2->next;
}
return true;
```
