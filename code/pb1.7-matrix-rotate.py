def rotate(m):
    n = len(m)
    for r in range(n):
        for c in range(r + 1, n):
            m[r][c], m[c][r] = m[c][r], m[r][c]
        m[r].reverse()
    return m

m = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
print(rotate(m))  # [[7, 4, 1], [8, 5, 2], [9, 6, 3]]
