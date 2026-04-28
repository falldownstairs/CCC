
def search(row,column,counter):
    row = row
    column = column
    if row < 0 or row > r-1:
        return
    if column < 0 or column > c-1:
        return
    if row == r-1 and column == c-1:
        solutions.append(counter)
        return
    if explored_tiles[row][column] <= counter:
        return

    explored_tiles[row][column] = counter

    match town_map[row][column]:
        case "+":
            search(row+1,column,counter+1)
            search(row,column+1,counter+1)
            search(row-1,column,counter+1)
            search(row,column-1,counter+1)
        case "*":
            pass
        case "-":
            search(row,column+1,counter+1)
            search(row,column-1,counter+1)
        case "|":
            search(row-1,column,counter+1)
            search(row+1,column,counter+1)
            

    
t = int(input())
for _ in range(t):
    solutions = []
    town_map = []
    r = int(input())
    c = int(input())
    for i in range(r):
        line = list(input())
        town_map.append(line)
    explored_tiles = [[r*c+1 for i in range(c)] for i in range(r)]
    search(0,0,1)
    if len(solutions)>0:
        print(min(solutions))
    else:
        print(-1)

    