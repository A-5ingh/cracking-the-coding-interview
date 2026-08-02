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

print(checkPermutation('aa', 'ab'))
print(checkPermutation('abc', 'cba'))