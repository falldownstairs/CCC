grids = int(input())
rows = int(input())
cols = int(input())
room = []
total = 0
roomsList = []
for _ in range(rows):
    room.append([i for i in input()])
def search(row,col):
    global total
    if row > rows-1 or row < 0 or col>cols-1 or col <0:
        return 0
    elif room[row][col] == 'I':
        return 0
    elif room[row][col] == 'F':
        return 0
    else:
        total +=1
        room[row][col] = "F"
        search(row+1,col)
        search(row,col+1)
        search(row-1,col)
        search(row,col-1)
for i in range(rows):
    for j in range(cols):
        if room[i][j] == "F" or room[i][j] == "I":
            pass
        else:
            total = 0
            search(i,j)
            roomsList.append(total)


roomsList.sort(reverse=True)

totalRooms = 0

for i in roomsList:
    if i > grids:
        break
    else:
        grids -= i
        totalRooms += 1

if totalRooms==1:
    print(f"{totalRooms} room, {grids} square metre(s) left over")

else:
    print(f"{totalRooms} rooms, {grids} square metre(s) left over")

