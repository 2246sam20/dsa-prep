# Group 1 — Foundation
# Patterns: Array · HashMap · Two Pointer · Sliding Window · Intervals · Greedy · TreeMap · Utilities
# Prerequisite: none — this is the base everything else builds on
# Daily read: open this when working on any Group 1 pattern (3 min)

---

## ── ARRAY ───────────────────────────────────────────────────────────────────
# Real world: numbered lockers in a row — instant access by position.

```java
Arrays.sort(arr);                                        // ascending
Arrays.sort(arr, (a, b) -> a[0] - b[0]);                // 2D array by col 0
Arrays.fill(arr, -1);                                    // fill entire array
Arrays.fill(arr, from, to, -1);                          // fill range [from, to)
Arrays.copyOf(arr, newLength);
int[][] deepCopy = Arrays.stream(grid).map(int[]::clone).toArray(int[][]::new);

// Prefix sum — O(1) range queries after O(n) build
int[] prefix = new int[n + 1];
for (int i = 0; i < n; i++) prefix[i + 1] = prefix[i] + nums[i];
int rangeSum = prefix[r + 1] - prefix[l];               // sum of nums[l..r]
```

⚠️ Watch out: prefix array is size n+1, not n. `prefix[i+1] = prefix[i] + nums[i]`. Range query is `prefix[r+1] - prefix[l]`.

---

## ── HASHMAP ─────────────────────────────────────────────────────────────────
# Real world: a dictionary — look up any word instantly by its spelling.

```java
Map<Integer, Integer> map = new HashMap<>();
map.put(key, val);
map.get(key);                                            // null if missing
map.getOrDefault(key, 0);                                // safe default
map.containsKey(key);
map.remove(key);
map.merge(key, 1, Integer::sum);                         // increment count cleanly
map.computeIfAbsent(key, k -> new ArrayList<>());        // init if missing
map.getOrDefault(key, new ArrayList<>());                // does NOT store default

// Iterate entries
for (Map.Entry<Integer, Integer> e : map.entrySet()) {
    e.getKey(); e.getValue();
}

// Frequency map pattern
Map<Character, Integer> freq = new HashMap<>();
for (char c : s.toCharArray()) freq.merge(c, 1, Integer::sum);

// Complement lookup (two-sum pattern) — store value→index, check complement before insert
Map<Integer, Integer> seen = new HashMap<>();
for (int i = 0; i < nums.length; i++) {
    int complement = target - nums[i];
    if (seen.containsKey(complement)) return new int[]{i, seen.get(complement)};
    seen.put(nums[i], i);                                // insert AFTER check
}

// Prefix sum + HashMap (subarray sum = k)
Map<Integer, Integer> prefixCount = new HashMap<>();
prefixCount.put(0, 1);                                   // empty prefix
int sum = 0, result = 0;
for (int num : nums) {
    sum += num;
    result += prefixCount.getOrDefault(sum - k, 0);
    prefixCount.merge(sum, 1, Integer::sum);
}
```

⚠️ Watch out: `getOrDefault` with a new list does NOT store it — use `computeIfAbsent` when you need to add to the list afterward.
⚠️ Complement lookup: always check BEFORE inserting — prevents pairing element with itself.

---

## ── HASHSET ──────────────────────────────────────────────────────────────────
# Real world: a bouncer's list — O(1) "is this person on the list?" with no duplicates allowed.

```java
Set<Integer> set = new HashSet<>();
set.add(n);
set.contains(n);   // O(1)
set.remove(n);     // O(1) — returns true if element existed

// Intersection — put SMALLER array in set, result Set deduplicates for free
Set<Integer> set1 = new HashSet<>();
for (int n : nums1) set1.add(n);
Set<Integer> res = new HashSet<>();
for (int n : nums2) if (set1.contains(n)) res.add(n);
return res.stream().mapToInt(Integer::intValue).toArray();

// Cycle detection — track visited states
Set<Integer> seen = new HashSet<>();
while (!seen.contains(n)) {
    seen.add(n);
    n = next(n);                                            // compute next state
}
// n now in seen → cycle detected

// Sequence start — only count from smallest in chain (n-1 not in set)
Set<Integer> set = new HashSet<>();
for (int n : nums) set.add(n);
int max = 0;
for (int n : set) {                                        // iterate SET not array
    if (!set.contains(n - 1)) {
        int len = 1;
        while (set.contains(++n)) len++;
        max = Math.max(max, len);
    }
}
```

⚠️ Watch out: iterate over the **set**, not the original array — duplicates in array cause repeated counting.
⚠️ Intersection result must be a Set, not List — List accumulates duplicates from nums2.
⚠️ `List.toArray(new int[0])` won't compile — use `stream().mapToInt(Integer::intValue).toArray()`.

---

## ── TWO POINTER ─────────────────────────────────────────────────────────────
# Real world: two people walking toward each other — they meet somewhere in the middle.

```java
// Opposite ends (sorted array problems)
int left = 0, right = arr.length - 1;
while (left < right) {
    if (arr[left] + arr[right] == target) { /* found */ left++; right--; }
    else if (arr[left] + arr[right] < target) left++;
    else right--;
}

// Opposite ends — FIX LARGEST + COUNT PAIRS (triangle / "pair beats a target") · card: valid-triangle-number-solved.md
// Sort first. Outer loop fixes the target (largest side) from the END; pointers scan the prefix [0..i-1].
// sum > target → every left..right-1 pairs with right: count right-left in one step, right--.
// sum <= target → left is too small for ALL remaining partners: left++. Pointers never reset within an i.
Arrays.sort(arr);
int cnt = 0;
for (int i = arr.length - 1; i >= 2; i--) {
    int left = 0, right = i - 1;
    while (left < right) {
        if (arr[left] + arr[right] > arr[i]) { cnt += right - left; right--; }
        else left++;
    }
}

// Skip non-valid characters (palindrome pattern)
while (left < right) {
    while (left < right && !Character.isLetterOrDigit(s.charAt(left))) left++;
    while (left < right && !Character.isLetterOrDigit(s.charAt(right))) right--;
    if (Character.toLowerCase(s.charAt(left)) != Character.toLowerCase(s.charAt(right))) return false;
    left++; right--;
}

// Slow / Fast pointer — MIDDLE of list
ListNode slow = head, fast = head;
while (fast != null && fast.next != null) {
    slow = slow.next;
    fast = fast.next.next;
}
// slow = middle when fast reaches end

// Slow / Fast pointer — REVERSE SECOND HALF + COMPARE (palindrome) · card: palindrome-linked-list-solved.md
// Reverse from slow (not slow.next): odd → shared middle compares to itself; even → exact halves.
// Loop on the reversed half (t2) — it is never longer than the first. Mutates the list.
ListNode prev = null;
while (slow != null) {
    ListNode nxt = slow.next;
    slow.next = prev;
    prev = slow;
    slow = nxt;
}
ListNode t1 = head, t2 = prev;
while (t2 != null) {
    if (t1.val != t2.val) return false;
    t1 = t1.next; t2 = t2.next;
}
return true;

// Slow / Fast pointer — CYCLE DETECTION (Floyd) · card: linked-list-cycle-solved.md
// Same skeleton, but check equality AFTER moving; fast hitting null = no cycle.
slow = head; fast = head;
while (fast != null && fast.next != null) {
    slow = slow.next;
    fast = fast.next.next;
    if (slow == fast) return true;   // collided inside the loop → cycle
}
return false;                        // fast fell off the end → no cycle

// Three pointer (sort colors / Dutch flag)
int lo = 0, mid = 0, hi = arr.length - 1;
while (mid <= hi) {
    if (arr[mid] == 0) swap(arr, lo++, mid++);
    else if (arr[mid] == 1) mid++;
    else swap(arr, mid, hi--);
}

// Same-direction scan+place (move zeroes / in-place partition)
// left = next write slot, right scans ahead
int left = 0;
for (int right = 0; right < nums.length; right++) {
    if (nums[right] != 0) {
        int tmp = nums[left];
        nums[left] = nums[right];
        nums[right] = tmp;
        left++;
    }
}
```

⚠️ Watch out: skip condition must ALSO check `left < right` — pointers can cross during skipping. Always guard both inner while loops.
⚠️ Watch out (count-pairs): fix the LARGEST side, not the smallest. Fixing the smallest leaves both moves "helpful" on failure, so `right--` drops pairs a bigger `left` would validate → undercount. Strict `>` (== is degenerate).

---

## ── SLIDING WINDOW ──────────────────────────────────────────────────────────
# Real world: a camera panning across a scene — expand right to see more, shrink left when invalid.

```java
// Variable window — expand until invalid, shrink until valid again
int left = 0, right = 0, result = 0;
Map<Character, Integer> freq = new HashMap<>();

while (right < s.length()) {
    freq.merge(s.charAt(right), 1, Integer::sum);        // expand right

    while (/* window invalid */) {                        // shrink left
        freq.merge(s.charAt(left), -1, Integer::sum);
        if (freq.get(s.charAt(left)) == 0) freq.remove(s.charAt(left));
        left++;
    }
    result = Math.max(result, right - left + 1);
    right++;
}

// Fixed window — size k (frequency map variant)
int left = 0;
Map<Character, Integer> smap = new HashMap<>();
while (right < s.length()) {
    smap.merge(s.charAt(right), 1, Integer::sum);          // expand right
    if (right - left + 1 == k) {                           // window full
        // record answer (e.g. pmap.equals(smap))
        smap.merge(s.charAt(left), -1, Integer::sum);      // shrink left
        if (smap.get(s.charAt(left)) == 0) smap.remove(s.charAt(left));
        left++;
    }
    right++;
}

// Fixed window — size k (array/index variant)
// e.g. distinct-subarray max sum: freq map, window valid when map.size()==k,
// erase key at count 0 on removal → maximum-sum-distinct-subarrays-length-k-solved.md
for (int right = 0; right < arr.length; right++) {
    // add arr[right] to window
    if (right >= k) { /* remove arr[right - k] from window */ }
    if (right >= k - 1) { /* record answer */ }
}

// Matched counter trick (find all anagrams)
int matched = 0;
// matched == total unique chars needed → valid window
```

### Two-ends fixed window (prefix + suffix = k) · maximum-points-cards-solved.md
When you may take exactly k items but only from the two ENDS of the array, the taken items are
always some prefix + some suffix. Equivalently, the items you LEAVE form one contiguous block.
Slide the split: take i from the left, k-i from the right, for every i. O(k), O(1).

```cpp
int n = a.size();
int leftsum = 0, rightsum = 0;
for (int i = 0; i < k; i++) leftsum += a[i];   // prime: all k from left
int best = leftsum;
for (int i = 0; i < k; i++) {
    leftsum  -= a[k - i - 1];                   // give one back from left end
    rightsum += a[n - i - 1];                   // take one more from right end
    best = max(best, leftsum + rightsum);
}
return best;
// Complement view: best = total - (min contiguous window of size n-k)  → O(n)
```

⚠️ Watch out: window size = `right - left + 1`. For matched counter, decrement matched only when count goes from 1→0 (just became unmatched), not every time you remove. Two-ends variant: the opposite-end indices `a[k-i-1]` (left, removing) vs `a[n-i-1]` (right, adding) are an off-by-one trap — re-derive with a tiny example.

---

## ── INTERVALS ───────────────────────────────────────────────────────────────
# Real world: meeting time slots — find conflicts, merge overlaps, count rooms needed.

```java
// Sort by start time (merge intervals)
Arrays.sort(intervals, (a, b) -> a[0] - b[0]);

// Sort by end time (greedy — minimize removals)
Arrays.sort(intervals, (a, b) -> a[1] - b[1]);

// Overlap check: [a,b] and [c,d] overlap when c <= b (after sorting by start)
// Merge: new end = Math.max(current[1], next[1])

// Merge intervals pattern
List<int[]> result = new ArrayList<>();
result.add(intervals[0]);
for (int i = 1; i < intervals.length; i++) {
    int[] last = result.get(result.size() - 1);
    if (intervals[i][0] <= last[1]) last[1] = Math.max(last[1], intervals[i][1]);
    else result.add(intervals[i]);
}

// Count rooms / max overlapping (min-heap of end times) — Meeting Rooms II
int minMeetingRooms(vector<vector<int>>& intervals) {
    sort(intervals.begin(), intervals.end());                 // by start
    priority_queue<int, vector<int>, greater<int>> pq;        // min-heap of end times
    int rooms = 0;
    for (auto& iv : intervals) {
        while (!pq.empty() && pq.top() <= iv[0]) pq.pop();    // free rooms already ended
        pq.push(iv[1]);                                       // occupy a room
        rooms = max(rooms, (int)pq.size());                   // peak concurrency
    }
    return rooms;
}
```

⚠️ Watch out: merge end = `Math.max(current[1], next[1])` NOT just `next[1]`. A smaller interval can be fully contained inside a larger one.

### Variant — greedy sort-by-end (minimum removals so the rest don't overlap)
# Real world: booking back-to-back talks in one hall — on a clash keep the talk that finishes first.
# Use when: "min intervals to remove / max intervals you can keep" (Non-Overlapping Intervals, Minimum Arrows to Burst Balloons)
# Sort by END (not start). On overlap drop curr and KEEP prev (earlier end). Touching endpoints = no overlap (`<`).

```cpp
int eraseOverlapIntervals(vector<vector<int>>& intervals) {
    if (intervals.empty()) return 0;
    sort(intervals.begin(), intervals.end(),
         [](const vector<int>& a, const vector<int>& b) { return a[1] < b[1]; });

    int prevEnd = intervals[0][1];
    int cnt = 0;
    for (int i = 1; i < (int)intervals.size(); i++) {
        if (intervals[i][0] < prevEnd) cnt++;       // overlap → drop curr
        else prevEnd = intervals[i][1];             // keep curr
    }
    return cnt;                                      // min removals
}
```

⚠️ Watch out: the heap / max-overlap (rooms) snippet above counts concurrency, NOT removals — chain [1,3],[2,5],[4,7],[6,9],[8,11],[10,13] has max overlap 2 but needs 3 removals. Never move `prevEnd` on an overlap.

---

## ── GREEDY ──────────────────────────────────────────────────────────────────
# Real world: a loop road trip — run dry after town C and every town you passed is a worse start, so skip past C.

### Variant — reset start on negative run (circular route, find the feasible start)
# Use when: "pick the start index so the running balance never goes negative over a full loop" (Gas Station)
# One pass, no wrap-around walk. `run` resets on failure, `total` never does.

```cpp
// Circular route: find the start from which the running balance never goes negative
int start = 0, run = 0, total = 0;
for (int i = 0; i < n; i++) {
    int d = gain[i] - loss[i];
    total += d;
    run += d;
    if (run < 0) {          // every start in [start..i] fails
        start = i + 1;
        run = 0;
    }
}
return total >= 0 ? start : -1;
```

⚠️ Watch out: `run < 0`, not `<= 0`. Restart at `i+1`, not `i`. Without the `total` check an impossible loop still returns an index.

---

## ── TREEMAP ─────────────────────────────────────────────────────────────────
# Real world: a sorted phone book — you can jump to any entry and look left or right instantly.

```java
TreeMap<Integer, Integer> map = new TreeMap<>();
map.ceilingKey(x);    // smallest key >= x  → null if none
map.floorKey(x);      // largest key <= x   → null if none
map.higherKey(x);     // smallest key > x   → null if none
map.lowerKey(x);      // largest key < x    → null if none
map.firstKey();       // minimum key
map.lastKey();        // maximum key
map.pollFirstEntry(); // remove and return min entry
map.pollLastEntry();  // remove and return max entry
map.headMap(x);       // submap with keys strictly < x
map.tailMap(x);       // submap with keys >= x
```

⚠️ Watch out: `ceilingKey` / `floorKey` return null if no such key exists. Always null-check: `if (map.ceilingKey(x) != null)`.

---

## ── COMMON JAVA UTILITIES ───────────────────────────────────────────────────

```java
// String / char
char[] chars = s.toCharArray();
new String(chars);
s.charAt(i);
s.substring(lo, hi);          // [lo, hi) exclusive end
s.indexOf(c);
s.contains(sub);
String.valueOf(intVal);
StringBuilder sb = new StringBuilder();
sb.append(c); sb.deleteCharAt(sb.length() - 1); sb.toString();

// Character checks
Character.isLetterOrDigit(c);
Character.isDigit(c); Character.isLetter(c);
Character.toLowerCase(c); Character.toUpperCase(c);
c - 'a';    // char to 0-based index
(char)('a' + i);   // index to char

// Integer limits
Integer.MAX_VALUE;   // ~2.1 billion
Integer.MIN_VALUE;
Long.MAX_VALUE;      // use when multiplying large ints — overflow guard
Math.max(a, b); Math.min(a, b); Math.abs(x);

// Collections
Collections.reverse(list);
Collections.sort(list);
List.copyOf(list);            // immutable copy
new ArrayList<>(list);        // mutable copy
new ArrayList<>(Arrays.asList(1, 2, 3));
```
