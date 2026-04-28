c,r = [int(i) for i in input().split()]
curr_x,curr_y = 0,0
while True:
    x,y = [int(i) for i in input().split()]
    if x==0 and y==0:
        break
    curr_x += x
    curr_y += y

    if curr_x > c:
        curr_x = c
    elif curr_x < 0:
        curr_x = 0
    if curr_y > r:
        curr_y = r
    elif curr_y < 0:
        curr_y = 0
    print(curr_x, curr_y)