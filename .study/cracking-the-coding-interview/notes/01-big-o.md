# Big O — Condensed Notes

## Key ideas
- **Big O = how runtime scales** with input N. Rate of increase, not speed.
- Drop constants: O(2N) → O(N). O(N) can be slower than O(N²) at small N.
- Drop non-dominant: O(N² + N) → O(N²), O(N + log N) → O(N).
- Space = memory too, **including recursion call stack**.
- Order: **O(1) < O(log N) < O(N) < O(N log N) < O(N²) < O(2^N) < O(N!)**
- Interview meaning = **tightest** bound, not academic upper bound.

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

### Recursive runtimes — critical pattern
- **Multiple branches → O(branches^depth)** (commonly O(2^N)).
- `f(n) = f(n-1) + f(n-1)` → **O(2^N)**, NOT O(N²). Common mistake!
- Space = O(N) (one path on stack at a time).
- `fib(n-1) + fib(n-2)` → O(2^N); **memoization → O(N)**.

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

## REVISION REFERENCE (quiz misses — review before interviews)

### Space complexity (was weak)
- Space = **depth of recursion tree**, NOT total calls.
- Rope-ladder mental model: hold whole path root→leaf at once.
- Recursion N deep = **O(N) space**, even with zero allocation.
- N calls finishing one-by-one (not on stack together) = **O(1)**.
- `sum(n)` N deep → O(N); `pairSum` in loop → O(1). Array N → O(N), N×N → O(N²).

### Recursive runtime pattern (was uncertain)
- **b calls, depth d → O(b^d).** Two branches, depth N → O(2^N).
- Call tree: levels 2⁰, 2¹, 2²…; N levels → last = 2^N.
- Double recursion is **exponential**, not O(N²).
- One branch `f(n-1)` → **O(N)** time, **O(N)** space.
- **KEY:** depth matters. Balanced tree depth = log N → 2^(log N) = **O(N)**, not exponential!

### "Don't trust tree instincts" trap
- `sum = sum(left) + value + sum(right)` touches each node once → **O(N)**, not O(log N).
- log N only when search space **halved** per step (search), not when visiting every node.
- 2^N only when depth = N (input shrinks by 1). Input halves → depth log N → linear.

### Depth of a tree
- Depth = generations root→deepest leaf. Balanced N=8 → depth 3 (levels 1,2,4,8). Degenerate → depth 7.
- **Balanced: depth log N. Degenerate: depth ≈ N.**
- Traverse/sum: time **O(N)** either way; space follows depth → O(log N) vs O(N).

### Two-input trap
- Two inputs A, B nested → **O(A×B)**, NOT O(N²).
- Name them distinctly (s, a) — mixing N causes the "sort strings then sort array" error.
