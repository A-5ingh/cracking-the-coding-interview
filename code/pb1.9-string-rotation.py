def stringRotation(s1, s2):
    if len(s1) != len(s2):
        return False
    return s2 in (s1 + s1)

print(stringRotation("abcd", "bcda"))              # True
print(stringRotation("waterbottle", "erbottlewat"))  # True
print(stringRotation("waterbottle", "wobottleter"))  # False
print(stringRotation("ab", "abab"))                # False
