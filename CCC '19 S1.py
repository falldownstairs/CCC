grid = [1,2,3,4]

for i in list(input()):
    if i == "H":
        temp1 = grid[0]
        temp2 = grid[1]
        grid[0] = grid[2]
        grid[1] = grid[3]
        grid[2] = temp1
        grid[3] = temp2
    else:
        temp1 = grid[0]
        temp2 = grid[2]
        grid[0] = grid[1]
        grid[2] = grid[3]
        grid[1] = temp1
        grid[3] = temp2

print(grid[0],grid[1])
print(grid[2],grid[3])
        