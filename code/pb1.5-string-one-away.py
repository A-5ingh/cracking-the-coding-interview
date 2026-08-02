def oneAway(ip, op):
    diff = abs(len(ip) - len(op))
    if diff > 1:
        return False
    i, j, edits = 0, 0, 0
    while i < len(ip) and j < len(op):
        if len(ip) == len(op):
            if edits > 1:
                return False
            if ip[i] != op[j]:
                edits += 1
        else:
            if ip[i] != op[j]:
                edits += 1
                if len(ip) > len(op):
                    i += 1
                else:
                    j += 1
        i += 1
        j += 1
    return edits <= 1

print(oneAway("pale", "bale"))   # True  (replace)
print(oneAway("pales", "pale"))  # True  (remove)
print(oneAway("pale", "ple"))    # True  (remove)
print(oneAway("pale", "bake"))   # False (two replaces)
print(oneAway("pale", "pale"))   # True  (zero edits)
print(oneAway("", "a"))          # True  (insert)
