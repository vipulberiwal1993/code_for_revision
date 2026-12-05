# Longest Substring Without Repeating Characters

Given a string `s`, find the length of the longest substring without duplicate characters.

## How to Build the Intuition Step by Step

### Step 1: Start with a Typical Sliding Window Idea
A **sliding window** `[start, end)` represents a candidate substring with no duplicates:
- `end` expands forward to include new characters.
- `start` shrinks forward when a duplicate enters the window.

A naive way to check uniqueness is to scan the current window `s[start:end]` whenever `s[end]` is seen. That makes each step cost up to $O(N)$, leading to $O(N^2)$ time in the worst case.

### Step 2: Your Approach — Active Window + Deleting Stale Keys
Your `sliding_window` solution speeds up duplicate detection by storing active characters and their indices in `tracker`:
1. If `s[end]` is not in `tracker`, record `tracker[s[end]] = end` and advance `end`.
2. If `s[end]` is already in `tracker`, a duplicate exists inside the current window at `existingIndex = tracker[s[end]]`.
3. Move `start` past `existingIndex` (`start = existingIndex + 1`) while deleting `s[start]` from `tracker`.

**Why this works:** `tracker` always holds the exact set of characters currently inside `[start, end)`.  
**Time & Space Complexity:**
- **Time:** $O(N)$. Even though there is a `while` loop moving `start` forward, `start` only moves from `0` to `n - 1` across the entire run, and `end` also moves from `0` to `n` once. Each character is added and removed at most once.
- **Space:** $O(K)$, where $K$ is the size of the character set (at most $O(N)$ or bounded by alphabet size such as 128 ASCII).

### Step 3: Next Optimization — Jump `start` and Keep Stale Keys
Notice why deleting keys in the inner `while` loop is extra work:
- Once `start` jumps directly to `max(start, tracker[s[end]] + 1)`, any character at an index less than `start` is **outside** the active window.
- Even if an old index remains in `tracker`, it no longer belongs to `[start, end)`.
- We only treat `last_seen = tracker[s[end]]` as an active conflict if `last_seen >= start`. If `last_seen < start`, that previous occurrence is already behind the window, so we just update `tracker[s[end]] = end` and keep expanding.

#### Key Insight: Why `max(start, last_seen + 1)` Is Required
Suppose `s = "abba"`:
1. `i = 0` (`'a'`): window `"a"`, `start = 0`, `tracker = {'a': 0}`.
2. `i = 1` (`'b'`): window `"ab"`, `start = 0`, `tracker = {'a': 0, 'b': 1}`.
3. `i = 2` (`'b'`): duplicate `'b'` at index `1` (`>= start`). Jump `start = 1 + 1 = 2`. Window is `"b"`, `tracker = {'a': 0, 'b': 2}`.
4. `i = 3` (`'a'`): `tracker['a']` is `0`, which is **less than `start` (`2`)**. `'a'` is already outside `"b"`. Without `max(start, ...)`, setting `start = 0 + 1 = 1` would pull `start` backward into an invalid window containing `'b'` twice. Using `start = max(start, last_seen + 1)` keeps `start = 2`, giving valid window `"ba"` (length `2`).

## Code Implementations

### Approach A: Active Map with Deletion (Your Solution)

```python
def sliding_window_delete(s):
    tracker = {}
    start = 0
    end = 0
    ans = 0

    while end < len(s):
        if s[end] not in tracker:
            tracker[s[end]] = end
            end += 1
        else:
            existing_index = tracker[s[end]]
            while start <= existing_index:
                del tracker[s[start]]
                start += 1
        ans = max(ans, end - start)

    return ans
```

### Approach B: Jump `start` Without Deleting from Map

```python
def length_of_longest_substring(s):
    last_index = {}
    start = 0
    ans = 0

    for end, ch in enumerate(s):
        if ch in last_index and last_index[ch] >= start:
            start = last_index[ch] + 1

        last_index[ch] = end
        ans = max(ans, end - start + 1)

    return ans
```

## Quick Comparison

| Aspect | Approach A (Delete from Map) | Approach B (Jump `start`, Keep Map) |
| :--- | :--- | :--- |
| **Map Meaning** | Only characters currently in `[start, end)` | Most recent index of every seen character |
| **Duplicate Check** | `s[end] in tracker` | `ch in last_index and last_index[ch] >= start` |
| **Window Shrink** | `while` loop deleting `s[start]` and incrementing `start` | Direct jump: `start = last_index[ch] + 1` |
| **Time Complexity** | $O(N)$ | $O(N)$ (fewer operations/loop iterations in practice) |
| **Space Complexity** | $O(K)$ | $O(K)$ |
