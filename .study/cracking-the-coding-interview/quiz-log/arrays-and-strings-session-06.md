# Quiz Log — Arrays & Strings Session 6

**Date:** 2026-08-03
**Unit:** arrays-and-strings
**Format:** technical-interview (code written by learner, executed before judging)

## Problem 1.3 — URLify

Replace spaces with %20 in-place; input is char array with buffer at end, given true length.

### Learner's thinking
- Correct instinct: count spaces first (noted buffer), then edit.
- Initially proposed block-shifting from each space → O(n²) trap; probed toward "edit backwards."
- Derived two-pointer-from-the-end on own: pointer 1 reads true content backwards, pointer 2 writes output backwards.

### Solution
```python
def urlify(arr, l):
    i, j = l - 1, len(arr) - 1
    while i >= 0:
        if arr[i] != " ":
            arr[j] = arr[i]; j -= 1
        else:
            for c in "02%":
                arr[j] = c; j -= 1
        i -= 1
    return arr
```
- Result: ALL 7 PASS with correct-sized buffers.
- Complexity: O(n) time, O(1) space. Stated correctly by learner.

### Test-data lesson (mine)
- My first test gave OVERSIZED buffers (more trailing space than trueLength + 2*spaces) → leftover junk at front of output. Correct buffer size is exactly trueLength + 2*spaceCount. Both "failures" were my bad test data, not the code.
- Lesson reinforced: verify test expectations before trusting a FAIL.

### Interview polish noted
- `"02%"` writes the replacement reversed because filling backwards. Be ready to explain WHY it's reversed.
- Book writes it explicitly (str[index-1]='0', [index-2]='2', [index-3]='%').

## Key takeaways recorded for revision
- In-place string growth → edit BACKWARDS, never forward (forward overwrites unread chars).
- Two pointers both at end: p1 reads true content, p2 writes output.
- Buffer size = trueLength + 2*spaceCount (each space adds 2 chars).
