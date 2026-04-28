from sys import setrecursionlimit

setrecursionlimit(10**6)

rows = int(input())
cols = int(input())
board = []
found = []
d = {}
possible = False
for i in range(rows):
    board.append([int(i) for i in input().split()])


for i in range(1000001):
    d[i] = []

for i in range(len(board)):
    for j in range(len(board[0])):
            d[board[i][j]].append((i+1,j+1))
        

def dfs(row,col):
    global possible
    if row*col == board[0][0]:
        possible = True
        return
    if possible:
        return
    n = row * col
    if n in found:
        return
    else:
        found.append(n)
        for i in d[n]:
            dfs(i[0],i[1])
    
    # else:
    #     found.append(n)
    #     for i in range(len(board)):
    #         for j in range(len(board[0])):
    #             if board[i][j] == n:
    #                 if i <= rows and j <= cols:
    #                     dfs(i,j)
    #                 if j <= cols and i <= rows:
    #                     dfs(j,i)
    #     # for i in range(1,int(n**0.5+1)):
    #     #     if n/i == int(n/i):
    #     #         n1 = int(n/i)
    #     #         n2 = i
    #     #         if n1 < rows and n2 < cols:
    #     #             dfs(n1,n2)
    #     #         if n1 < cols and n2 < rows:
    #     #             dfs(n2,n1)
    return
    
dfs(rows,cols)

if possible:
    print("yes")
else:
    print("no")

