# Arrays and Strings Flashcards

## Q: What is the average-case lookup time for a hash table? Worst case?
A: O(1) average with a good implementation; O(N) worst case if collisions are heavy.

## Q: How does a simple hash table store key/value pairs (implementation)?
A: Array of linked lists. Compute hash code → map to index via hash % array_length → store in the linked list at that index (collisions handled by the list).

## Q: What is the amortized insertion time for an ArrayList, and why?
A: O(1). When the array is full it doubles in size (O(N) copy), but that happens rarely — total copies to insert N elements are N/2 + N/4 + … + 1 < N, so it's O(1) on average.

## Q: What is the time complexity of `sentence += w` in a loop over n strings of length x? Why?
A: O(x·n²). Each concatenation copies the entire growing string: x + 2x + 3x + … + nx = O(xn²). StringBuilder avoids this.

## Q: What is the complexity with StringBuilder instead?
A: O(x·n) — it collects the strings in a resizable array and copies once at the end.

## Q: What technique does Is Unique (1.1) most directly use?
A: A boolean array (or set/bit vector) to mark characters seen; returns false on the first repeat. O(N).

## Q: What technique does Check Permutation (1.2) use?
A: Count characters in an array of size 128/256 (ASCII), decrement with the second string; all zero = permutation. O(N).

## Q: How does Palindrome Permutation (1.4) check? What's the key insight?
A: Count characters; a palindrome permutation has at most ONE character with an odd count. O(N).

## Q: What's the signature trick for String Rotation (1.9)?
A: s2 is a rotation of s1 if and only if s2 is a substring of s1 + s1 (using isSubstring once). O(N).

## Q: What's the key insight for One Away (1.5)?
A: Two pointers; allow at most one insert/remove/replace — when lengths differ by 1 it's insert/remove, when equal it's at most one replace.

## Q: What's the strategy for Rotate Matrix (1.7)?
A: Rotate layer by layer, swapping 4 cells at a time (top→right→bottom→left) in place. O(N²) time, O(1) space.

## Q: What's the trick for Zero Matrix (1.8) to avoid extra space?
A: Use the first row and first column as markers for zero rows/cols instead of allocating a second matrix. O(MN) time.

## Q: Why is a balanced-BST hash table alternative useful?
A: O(log N) lookup, potentially less space, and keys can be iterated in sorted order.
