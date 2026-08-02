def checkPermutation(s1, s2):
    if len(s1) != len(s2):
        return False

    for c in s1:
        if c not in s2:
            return False

    for c in s2:
        if c not in s1:
            return False

    return True

def checkPermutationSort(s1, s2):
    return sorted(s1) == sorted(s2)


def checkPermutationCount(s1, s2):
    if len(s1) != len(s2):
        return False
    counts = {}
    for c in s1:
        counts[c] = counts.get(c, 0) + 1
    for c in s2:
        if counts.get(c, 0) == 0:
            return False
        counts[c] -= 1
    return True

print(checkPermutation('aa', 'ab'))     # False
print(checkPermutation('abc', 'cba'))   # True
print(checkPermutation('aab', 'abb'))   # True — known bug (existence only, no counts; should be False)
print(checkPermutationSort('aab', 'abb'))  # False
print(checkPermutationSort('abc', 'cba'))  # True
print(checkPermutationCount('aab', 'aba'))  # True
print(checkPermutationCount('aa', 'ab'))    # False
