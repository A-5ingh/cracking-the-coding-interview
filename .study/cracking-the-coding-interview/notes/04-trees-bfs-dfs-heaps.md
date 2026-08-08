# Trees, BFS, DFS & Heaps

## Trees — core concepts
- **Tree** = nodes with one root, children links, **no cycles**; **leaf** = no children; **height** = longest root→leaf path
- **Binary tree** = each node has ≤ 2 children (`left`, `right`)
- **BST** = all left descendants < node ≤ all right descendants → **in-order = sorted order**
- Tree types: balanced (~O(log n) ops), complete (filled left→right), full (0 or 2 children), perfect (both, 2^k − 1 nodes)
- **Traversals** (all DFS except BFS):
  - pre-order: visit → left → right (root first)
  - in-order: left → visit → right (BST → sorted)
  - post-order: left → right → visit (delete/compute sizes)

## BFS vs DFS — the one-line story
- **Queue (`popleft`) = FIFO = BFS** = oldest-first → fans out wide → level-by-level
- **Stack (`pop`) = LIFO = DFS** = newest-first → dives to leaf → deep
- **Recursion = call stack = DFS** (recursion is a stack)
- The DS choice IS the algorithm choice — same code, change `pop`↔`popleft`, change traversal

### Why queue forces BFS
FIFO → level-1 nodes enqueued before level-2 → level 1 always served first → **impossible to reach level 2 before level 1**. Children join the line when their *parent* is served; each node served exactly once (tree = no cycles).

## BFS level-order (grouped by level) — 4.3 List of Depths
```python
def levelOrder(root):
    line = deque([root])
    result = []
    while line:                    # until line drains
        level_size = len(line)     # count line BEFORE serving → level boundary
        level = []
        for _ in range(level_size):
            node = line.popleft()
            level.append(node.value)
            if node.left:  line.append(node.left)
            if node.right: line.append(node.right)
        result.append(level)
    return result
```
- **Time: O(n)** — every node served once; levels/height irrelevant (only binary search is O(log n))
- **Space: O(n)** worst case — queue = **widest level** (~n/2 for bushy tree), NOT depth
- Key line: `level_size = len(line)` captured before serving groups by level

## Graphs — vs trees
- **Graph** = nodes + edges, **cycles possible**; tree = graph with no cycles
- **From scratch mental model:**
  - Graph = dots (nodes) + lines (edges)
  - **Directed** = arrows (one-way); **undirected** = both ways → write each edge **twice** in code
  - In code = **dict**: `graph[node]` → list of nodes its arrows point to (O(1))
  - Nodes are unique (dict keys); "travel" = `graph[current]` → next options
  - Alternatives: list-of-lists when nodes are ints `0..n-1` (common in LeetCode)
- The ONLY code difference in BFS/DFS: **`visited` set** (mark when enqueued)
  - Without it: multiple paths → **duplicate visits**; true cycle → **infinite loop**
- Representations:
  - **Adjacency list** (default): `dict[node] -> [neighbors]` — O(1) neighbor lookup
  - Adjacency matrix: n×n booleans; slower for sparse graphs (scan all n per node)
- BFS graph skeleton:
  ```python
  q = deque([start]); visited = {start}
  while q:
      node = q.popleft()
      for nxt in graph[node]:
          if nxt not in visited:
              visited.add(nxt); q.append(nxt)
  ```
- **Mark visited at ENQUEUE time**, not dequeue — else same node enqueued twice
- Time O(V+E), space O(V) — every node+edge touched once

## Heaps + heapq
- **Min-heap** = complete binary tree, every parent ≤ children; **root = min always**
- NOT FIFO, NOT sorted — just "root is min". `h[0]` is min in O(1) no matter what's pushed
- Ops: `heappush`/`heappop` O(log n), `h[0]` O(1), `heapify` O(n) build, `nlargest`/`nsmallest` O(n log k)
- **Max-heap**: store `-x`, negate back on read (heapq is min-only)
- **Top-K pattern** (17.14 Smallest K): keep heap of size K
  - smallest K → **max-heap** of size K (evict root when smaller arrives)
  - largest K → **min-heap** of size K (evict root when larger arrives)
  - O(n log K), beats sorting's O(n log n)

## Common pitfalls
- **BFS is NOT recursive** — book: "(false) assumption that BFS is recursive. It's not. It uses a queue."
- **`pop(0)` is O(n)** (shifts all elements); always `deque.popleft()` for O(1)
- **`deque` ≠ `dequeue`**: deque = container ("deck"), dequeue = verb (remove from front), enqueue = verb (add to back)
- Loop condition = **line non-empty**, not "current node has kids"
- When serving, kids of the *served* node join back (`node.left/right`), never the root (`s`)

## SOLUTION NOTES
### levelOrder (4.3 List of Depths) — learner's solution
- **Technique:** BFS + level_size capture
- **Time:** O(n) | **Space:** O(n)
- **Learner approach:** iterative deque, `level_size = len(line)` before serving each batch
- **Book approach:** primary = DFS pre-order carrying `level+1`, append to `lists[level]` (O(depth) call-stack space); BFS given as alternative
- **Gap:** none on correctness; book prefers DFS for brevity, BFS is the classic interview answer + reusable for grids/graphs

### kthLargest (17.14 / LC 215) — size-k min-heap
- **Technique:** top-K size-k heap
- **Time:** O(n log k) | **Space:** O(k)
- **Learner's first try:** max-heap of ALL n elements (negate), pop k-1 → correct but O(n log n) time, O(n) space — full heap, not size-k
- **Canonical:** min-heap capped at k; evict root (smallest) when len > k; return h[0]
- **Gap:** learner conflated "pop k times" with "keep heap at size k"; both work, size-k wins on large-k/streaming
- Lesson: size-k heap NEVER stores all n; built-in nlargest does same O(n log k)
