# Big O Flashcards

## Q: What does Big O measure?
A: How an algorithm's runtime (or space) grows as the input size N increases — the rate of increase, not exact speed.

## Q: Which is faster as N grows large: O(N) or O(N²)?
A: O(N). Even if O(N) has a large constant, linear eventually beats quadratic as N grows.

## Q: Simplify O(2N).
A: O(N) — drop the constants.

## Q: Simplify O(N² + N) and O(N + log N).
A: O(N²) and O(N) — drop the non-dominant terms.

## Q: When do you ADD runtimes vs MULTIPLY them?
A: "Do this, then do that" → add (O(A + B)). "Do this for each time you do that" → multiply (O(A × B)).

## Q: What is the runtime of two sequential loops over one array?
A: O(N) — sequential work adds but the dominant term is still N.

## Q: What is the runtime of two nested loops over the same array?
A: O(N²).

## Q: What is the runtime of two nested loops over two different arrays A and B?
A: O(A × B) — NOT O(N²), because there are two distinct inputs. A very common mistake.

## Q: What is the runtime of a nested loop where j starts at i+1 (unordered pairs)?
A: O(N²) — it's about N²/2 pairs, still O(N²).

## Q: What is the runtime of binary search, and why?
A: O(log N). Each step halves the problem space, so it takes log₂N steps to get from N down to 1.

## Q: Why doesn't the base of a log matter in Big O?
A: Logs of different bases differ only by a constant factor, which is dropped.

## Q: Does the base of an exponent matter in Big O?
A: Yes. 2^N vs 8^N differ by a non-constant factor (8^N = (2³)^N = 2^(3N)), so they are different runtimes.

## Q: What is the runtime of a recursive function that calls itself twice each time, down to depth N?
A: O(2^N) — O(branches^depth). Not O(N²).

## Q: What is the space complexity of that same double-recursive function?
A: O(N) — only one path down the call stack exists at a time, even though there are 2^N total calls.

## Q: What is the runtime of fib(n) = fib(n-1) + fib(n-2)?
A: O(2^N). And with memoization (caching results), it becomes O(N).

## Q: What is amortized time for ArrayList insertion?
A: O(1) — occasional O(N) resizing costs are spread across all the cheap O(1) inserts.

## Q: What is the runtime of a loop that runs until x*x <= n (e.g. isPrime)?
A: O(√n).

## Q: A function sums all nodes in a balanced BST. Is it O(log N)?
A: No, it's O(N) — it touches every node once. Log N only appears when the search space is halved each step.

## Q: What is the runtime of factorial(n) with straight recursion n → n-1 → ... → 1?
A: O(n) time (and O(n) space for the stack).

## Q: What is the runtime of powersOf2(n) which recurses on n/2?
A: O(log N) — the input is halved each call.

## Q: What's the difference between best/worst/expected case and Big O/Omega/Theta?
A: Best/worst/expected describe runtime for particular inputs/scenarios. Big O/Omega/Theta describe upper/lower/tight bounds on the runtime. They're independent concepts.
