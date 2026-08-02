def urlify(arr, l):
    i, j = l - 1, len(arr) - 1
    while i >= 0:
        if arr[i] != " ":
            arr[j] = arr[i]
            j -= 1
        else:
            for c in "02%":
                arr[j] = c
                j -= 1
        i -= 1
    return arr


def urlify_string(s):
    arr = list(s + " " * (s.count(" ") * 2))
    return "".join(urlify(arr, len(s)))

print(urlify_string("Mr John Smith"))  # Mr%20John%20Smith
print(urlify_string("ab c"))           # ab%20c
print(urlify_string("a b"))            # a%20b
