def palindromPermutation(s):
    seen = {}
    s = s.lower().replace(" ", "")
    for c in s:
        if c in seen:
           seen[c] += 1
        else:
           seen[c] = 1
    odd_count = 0
    for c in seen:
        if seen[c] % 2 == 1:
           odd_count += 1

    return odd_count <= 1