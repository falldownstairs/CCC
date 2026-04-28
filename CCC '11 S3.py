import math

grids = {
    1:[
        [0,0,0,0,0],
        [0,0,0,0,0],
        [0,0,0,0,0],
        [0,0,1,0,0],
        [0,1,1,1,0]
    ]
}
def search(m,x,y):
    if m == 0:
        return "empty"
    g_size = int(math.pow(5,m-1))
    m_size = int(math.pow(5,m))


    if int(x/g_size) == 2 and int(y/g_size) == 3:
        return "crystal"

    
    if int(x/g_size) in range(1,4) and int(y/g_size) == 4:
        return "crystal"
    
    if y in range(g_size*3,g_size*4) and x in range(g_size,g_size*2):
        return search(m-1,x-g_size,y-g_size*3)
    
    if y in range(g_size*2,g_size*3) and x in range(g_size*2,g_size*3):
        return search(m-1,x-g_size*2,y-g_size*2)
    
    if y in range(g_size*3,g_size*4) and x in range(g_size*3,g_size*4):
        return search(m-1,x-g_size*3,y-g_size*3)
    
    if m == 0:
        return "empty"
    

    # for i in range(g_size*4,g_size*5):
    #     for j in range(g_size,g_size*4):
    #         if x == j and y == i:
    #             return "crystal"


    # for i in range(g_size*3,g_size*4):
    #     for j in range(g_size*2,g_size*3):
    #         if x == j and y == i:
    #             return "crystal"

    # for i in range(g_size*3,g_size*4):
    #     for j in range(g_size,g_size*2):
    #         if x == j and y == i:
    #             return search(m-1,x-g_size,y-g_size*3)
    
    # for i in range(g_size*2,g_size*3):
    #     for j in range(g_size*2,g_size*3):
    #         if x == j and y == i:
    #             return search(m-1,x-g_size*2,y-g_size*2)
    
    # for i in range(g_size*3,g_size*4):
    #     for j in range(g_size*3,g_size*4):
    #         if x == j and y == i:
    #             return search(m-1,x-g_size*3,y-g_size*3)
    # return "empty"
    
    # grids[m] = grid
    



for i in range(int(input())):
    line = [int(i) for i in input().split()]
    m,x,y = line[0],line[1],line[2]
    m_size = int(math.pow(5,m))-1
    print(search(m,m_size-x,m_size-y))

        
    
