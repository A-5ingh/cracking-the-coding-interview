def isUnique2(s):
    for i in range(len(s)):
        for j in range(i+1, len(s)):
            if s[i] == s[j]:
                return False
    return True


def isUnique(s):
    freq = {}
    for c in s:
        if c in freq:
            freq[c] += 1
        else:
            freq[c] = 1

    for c in freq:
        if freq[c] > 1:
           return False
    return True


def isUniqueSet(s):
    seen = set()
    for c in s:
        if c in seen:
            return False
        seen.add(c)
    return True


def isUniqueBits(s):
    checker = 0
    for c in s:
        bit = 1 << (ord(c) - ord('a'))
        if checker & bit:
            return False
        checker |= bit
    return True

print(isUnique("abcde"))
print(isUnique("abca"))
print(isUniqueSet("zebra"))
print(isUniqueBits("zebraa"))