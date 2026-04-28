def is_palindrome(s):
    return s == s[::-1]

def create_grid(n, m, r, c):
    grid = [['a' for _ in range(m)] for _ in range(n)]

    if r == n and c != m and m % 2 == 0:
        if c % 2 == 1:
            print("IMPOSSIBLE")
            return
        else:
            for i in range(2, n + 1):
                start, total, adder = 1, 0, m - 1
                while total < m - c:
                    grid[i-1][start-1] = 'b'
                    grid[i-1][start+adder-1] = 'b'
                    total += 2
                    adder -= 2
                    start += 1

    if c == m and r != n and n % 2 == 0 and r != 0:
        if r % 2 == 1:
            print("IMPOSSIBLE")
            return
        else:
            for i in range((r+2)//2, n - (r+2)//2 + 1):
                start, total, adder = 2, 0, n - 1
                while total < n - r:
                    grid[i-1][start-1] = 'b'
                    grid[i-1][start+adder-1] = 'b'
                    total += 2
                    adder -= 2
                    start += 1

    for i in range(r, n):
        grid[i][m-1] = 'c'

    for i in range(c, m):
        if grid[n-1][i] == 'c':
            grid[n-1][i] = 'd'
        else:
            grid[n-1][i] = 'b'

    rp, cp = 0, 0
    for row in grid:
        s = ''.join(row)
        if is_palindrome(s):
            rp += 1

    for i in range(m):
        col = ''
        for j in range(n):
            col += grid[j][i]
        if is_palindrome(col):
            cp += 1

    if rp == r and cp == c:
        for row in grid:
            print(''.join(row))
    else:
        print("IMPOSSIBLE")

create_grid(5, 5, 2, 2)