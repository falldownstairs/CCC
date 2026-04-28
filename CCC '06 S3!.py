

def buildingcheck(cordinates_list):
    for i in range(len(cordinates_list)):
        if cordinates_list[i] in cords_list:
            return 1
    last_cords = cordinates_list.pop(0)
    last_x = last_cords[0]
    last_y = last_cords[1]
    for i in range(len(cordinates_list)-1):
        x = cordinates_list[i][0]
        y = cordinates_list[i][1]
        temp_slope = None
        #only x change
        if x-last_x == 0 and y-last_y != 0:
            for between_y in range(last_y,y):
                if (x,between_y) in cords_list:
                    return 1
        #only y change
        elif x-last_x != 0 and y-last_y == 0:
            for between_x in range(last_x,x):
                if (between_x,y) in cords_list:
                    return 1
        #no change
        elif x-last_x == 0 and y-last_y == 0:
            break
        #x and y change
        else:
            temp_slope = (y-last_y)/(x-last_x)
            for i in range((x-last_x)+1):
                if i*slope+y1 - int(i*slope+y1) == 0:
                    if (i,i*temp_slope+y1) in cords_list:
                            return 1
        last_x = x
        last_y = y
    return 0


cords_list = []


line_cords = [int(i) for i in input().split()]
x1 = line_cords[0]
y1 = line_cords[1]
x2 = line_cords[2]
y2 = line_cords[3]

delta_y = (y2-y1)
delta_x = (x2-x1)

if delta_x == 0 or delta_y == 0:
    slope = 0
else:
    slope = delta_y/delta_x

for i in range((x2-y2)+1):
    if i*slope+y1 - int(i*slope+y1) == 0:
        cords_list.append((i,int(i*slope+y1)))


totaltouching = 0


for i in range(int(input())):
    input_line = [int(i) for i in input().split()]
    N = input_line.pop(0)
    building_cords = []

    for i in range(N):
        building_cords.append((input_line[i*2],input_line[i*2+1]))
    totaltouching += buildingcheck(building_cords)

print(totaltouching)
