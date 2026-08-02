def palindromePermutation(s):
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


def palindromePermutationBits(s):
    checker = 0
    for c in s.lower().replace(" ", ""):
        checker ^= 1 << (ord(c) - ord('a'))
    return bin(checker).count("1") <= 1

print(palindromePermutation("Tact Coa"))
print(palindromePermutation("aabbcd"))
print(palindromePermutationBits("carrace"))
print(palindromePermutationBits("hello"))
