def zeroMatrix(ma):
    m, n = len(ma), len(ma[0])
    row0_has_zeros, col0_has_zeros = -1, -1
    for r in range(m):
        for c in range(n):
            if ma[r][c] == 0:
                if r != 0 and c != 0:
                    ma[0][c] = 0
                    ma[r][0] = 0
                if r == 0:
                    row0_has_zeros = 0
                if c == 0:
                    col0_has_zeros = 0

    for r in range(1, m):
        for c in range(1, n):
            if ma[0][c] == 0:
                ma[r][c] = 0
            if ma[r][0] == 0:
                ma[r][c] = 0

    if row0_has_zeros > -1:
        ma[0] = [0] * n
    if col0_has_zeros > -1:
        for r in range(m):
            ma[r][0] = 0

    return ma

print(zeroMatrix([[1, 0, 3], [4, 5, 6], [7, 8, 9]]))   # [[0,0,0],[4,0,6],[7,0,9]]
print(zeroMatrix([[1, 2], [0, 4]]))                     # [[0,2],[0,0]]
