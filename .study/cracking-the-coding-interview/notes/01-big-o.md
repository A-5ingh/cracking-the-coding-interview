# Big O — Condensed Notes

## Key ideas
- **Big O = how runtime grows** as input size (N) grows. It's about the *rate of increase*, not exact speed.
- Drop constants: O(2N) → O(N). O(N) code can be slower than O(N²) for small inputs — Big O is about scaling.
- Drop non-dominant terms: O(N² + N) → O(N²), O(N + log N) → O(N).
- Space complexity counts memory too — including the call stack for recursion.
- Common runtimes, best to worst: **O(1) < O(log N) < O(N) < O(N log N) < O(N²) < O(2^N) < O(N!)**
- In interviews, Big O = tightest bound (industry meaning), not the academic "upper bound" meaning.

## Details

### How to compute
1. Count the work per step (usually O(1) per iteration).
2. Identify loops: sequential loops **add** (O(A + B)), nested loops **multiply** (O(A × B)).
3. "Do this, then do that" → add. "Do this *for each time* you do that" → multiply.

### Best / Worst / Expected case
- Three ways to describe runtime for specific inputs (e.g. quicksort: best O(N), worst O(N²), expected O(N log N)).
- Rarely discuss best case (any algorithm can be special-cased to O(1)).
- Expected ≈ worst for most algorithms; sometimes differ — describe both.
- Best/worst/expected ≠ big O/omega/theta. The former describe scenarios/inputs; the latter describe bounds (upper/lower/tight). Don't muddle them.

### Space complexity
- Creating an array of size N → O(N) space; N×N 2D array → O(N²).
- Recursion uses stack space: `sum(n)` recursing n deep = O(n) space. But N sequential calls that finish (not on stack simultaneously) = O(1) space.

### Amortized time (ArrayList example)
- When ArrayList doubles capacity: most inserts O(1), occasional insert O(N) (copy all elements).
- Sum of doublings 1+2+4+...+X ≈ 2X, so X inserts total O(2X) → **amortized O(1) per insert**.

### Log N runtimes
- **Binary search: halve the problem space each step → O(log N).** 2^k = N → k = log₂N.
- Same reason finding in a balanced BST is O(log N).
- Log base doesn't matter for Big O (differ by constant factor). Exponent base DOES matter (2^N vs 8^N differ hugely).

### Recursive runtimes — the critical pattern
- **Recursive function with multiple branches → O(branches^depth)** (commonly O(2^N)).
- Example: `f(n) = f(n-1) + f(n-1)` → O(2^N). Not O(N²) — common mistake!
- Space is only O(N) (only one path on the stack at a time).
- Fibonacci `fib(n-1) + fib(n-2)` → O(2^N); memoization turns it into O(N).
- Memoization = cache previously computed results → constant work per value.

### Two-variable runtimes
- Two different inputs A, B: nested loops = O(A×B), NOT O(N²). Keep both variables.
- When a problem has "length of string" and "length of array", use distinct names (s for string length, a for array length) to avoid the classic N-mixing error.

## Common pitfalls
1. Saying a double-recursive call is O(N²) — it's O(2^N).
2. Collapsing two different inputs to one N.
3. Forgetting recursion stack space in space complexity.
4. Adding constants back in ("it's O(2N) so it's more precise") — no, it's O(N).
5. Assuming a BST always means log N — `sum(tree nodes)` is O(N), log only appears with halving search.
6. `isPrime` loop to `x*x <= n` → O(√n), not O(n).

## Key examples & answers
- Two sequential loops over array → O(N)
- Nested loops over same array → O(N²)
- Nested loop `j = i+1` (unordered pairs) → O(N²) (≈N²/2)
- Nested loops over two arrays A,B → O(A×B)
- Reversing array (loop to N/2) → O(N)
- Sorting each of A strings (length S) then sorting array → O(A·S·(log A + log S))
- Summing all nodes in balanced BST → O(N)
- isPrime → O(√n)
- factorial(n) → O(n)
- permutation of string (n chars) → O(n²·n!)
- fib(n) → O(2^N); with memo → O(N)
- powersOf2(n) (halving) → O(log N)

## Practice problems (from book, Vl.1–Vl.12) — try before looking
1. product(a,b) loop b times → O(b)
2. power(a,b) recursive b calls → O(b)
3. mod(a,b) constant work → O(1)
4. div(a,b) while sum<=a → O(a/b)
5. sqrt helper binary search 1..n → O(log n)
6. sqrt guessing 1..√n → O(√n)
7. Unbalanced BST find → O(N) worst
8. Search non-BST binary tree → O(N)
9. copyArray using appendToNew → O(N²)
10. sumDigits halving n by 10 → O(log n) (base 10 → digits count)
11. printSortedStrings k length, 26 chars → O(k·26^k)
12. intersection (mergesort b + binary search per a) → O(a log a + b log b) (dominant mergesort terms)

## ELI5 explanation (if needed)
Big O answers: "If I make the input twice as big, does the algorithm take ~twice as long (O(N)), or 4× as long (O(N²)), or the same time (O(1))?" It's like asking how a recipe's cooking time changes when you double the ingredients — linear scaling (twice the ingredients, twice the time) vs quadratic (twice the ingredients, 4× the time) vs constant (still 10 min to boil water).

## REVISION REFERENCE (from quiz misses — review before interviews)

### Space complexity (was weak)
- Space = **depth of the recursion tree**, NOT the total number of calls.
- Mental model: rope ladder down a well — only one rung has your foot, but the ladder is N rungs long and you occupy the whole path. The stack holds the entire path root→current leaf.
- Each paused recursive call occupies stack memory → a recursion N deep = **O(N) space**, even with zero data allocation.
- N calls that finish one-by-one (not nested/on-stack simultaneously) = **O(1) space**.
- Examples: `sum(n)` recursing N deep → O(N) space. `pairSum` called in a loop, each returning → O(1) space.
- Arrays: size N → O(N) space; N×N → O(N²).

### Recursive runtime pattern (was uncertain)
- Rule: recursive function with **b calls per invocation**, recursing to **depth d** → **O(b^d)**.
- Two branches, depth N → **O(2^N)** (most common).
- Visualize as a call tree: levels have 2⁰, 2¹, 2², 2³… nodes; N levels → last level 2^N.
- Common mistake: calling double recursion "O(N²)" — wrong, it's exponential.
- Straight recursion `f(n-1)` (one branch) → **O(N)** time, **O(N)** space.
- **KEY NUANCE:** depth matters, not just branches. A balanced tree has depth log N, so 2^depth = 2^(log N) = **O(N)** — not exponential!

### The "don't trust tree instincts" trap
- `sum(node) = sum(left) + value + sum(right)` over a balanced BST touches every node exactly once → **O(N)**, not O(log N).
- Just because it's a balanced binary tree does NOT mean log N. Log N only appears when the search space is *halved* per step (search), not when you *visit every node* (sum/traverse).
- O(2^N) only applies when depth itself is N (input shrinks by 1 each call). When input halves (depth = log N), even branching gives 2^(log N) = N.

### Depth of a tree (visualized)
- Depth = number of generations from root to deepest leaf. Balanced tree of N=8: depth 3 (each level doubles nodes: 1,2,4,8). Degenerate (linked-list shaped) tree of N=8: depth 7 (one node per level).
- **Balanced:** depth = log N. **Degenerate:** depth ≈ N.
- `sum`/traverse always visits every node → time **O(N)** either way. Space follows DEPTH: balanced → O(log N), degenerate → O(N).
- Memory aid: recursion space = the rope ladder down the well — you hold the whole path root→leaf at once.

### Two-input trap (avoid)
- Two different arrays/inputs A, B → **O(A×B)** for nested, **NOT O(N²)**.
- Only collapse to one variable when it's truly the same input.

### Naming trap
- When a problem has two sizes (e.g. string length + array length), use distinct names (s, a) — mixing N causes wrong answers like the "sort strings then sort array" example.

### Amortized time
- ArrayList resizing: occasional O(N) copies are spread out → **amortized O(1)** per insert. Sum 1+2+4+…+X ≈ 2X over X inserts.
