def stringCompression(s):
    i, j, count = 0, 0, 0
    out = ""
    compress_len = 0

    while i < len(s) and j < len(s):
        if s[i] == s[j]:
            count += 1
            j += 1
            if j == len(s):
                compress_len += 1 + len(str(count))
        else:
            compress_len += 1 + len(str(count))
            count = 0
            i = j

    if compress_len >= len(s):
        return s

    i, j, count = 0, 0, 0
    out = ""

    while i < len(s) and j < len(s):
        if s[i] == s[j]:
            count += 1
            j += 1
            if j == len(s):
                out += s[i] + str(count)
        else:
            out += s[i] + str(count)
            count = 0
            i = j

    return out

print(stringCompression("aabcccccaaa"))  # a2b1c5a3
print(stringCompression("abc"))          # abc (a1b1c1 longer)
print(stringCompression("aa"))           # aa (a2 same length)
print(stringCompression("a" * 100))      # a100
