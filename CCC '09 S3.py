people = {
        1:[6],
        2:[6],
        3:[4,5,6,15],
        4:[3,5,6],
        5:[3,4,6],
        6:[1,2,3,4,5,7],
        7:[6,8],
        8:[7,9],
        9:[8,10,12],
        10:[9,11],
        11:[10,12],
        12:[9,11,13],
        13:[12,14,15],
        14:[13],
        15:[3,13],
        16:[17,18],
        17:[16,18],
        18:[16,17]
          }
SearchTiles = {}
Solutions = []
def makeFriend(x,y):
    if x in people.keys():
        people[x].append(y)
    else:
        people[x] = [y]
    if y in people.keys():
        people[y].append(x)
    else:
        people[y] = [x]
    
def deleteFriend(x,y):
    people[x].remove(y)
    people[y].remove(x)

def directFriends(x):
    return len(people[x])
def friendsOfFriends(x):
    exploredFriends = [x]
    friendCount = 0
    searchList = []
    for i in people[x]:
        exploredFriends.append(i)
        searchList.append(i)
    for i in searchList:
        for j in people[i]:
            if j not in exploredFriends:
                friendCount += 1
            exploredFriends.append(j)
    return friendCount

def findDistance(x,y,count):
    if y not in people.keys():
        return
    if x in SearchTiles.keys():
        if count < SearchTiles[x]:
            SearchTiles[x] = count
        else:
            return
    else:
        SearchTiles[x] = count
    if x == y:
        Solutions.append(count)
        return
    for i in people[x]:
        findDistance(i,y,count+1)

                        
                    
while True:
    input_line = input()
    match input_line:
        case "i":
            x = int(input())
            y = int(input())
            makeFriend(x,y)
        case "d":
            x = int(input())
            y = int(input())
            deleteFriend(x,y)
        case "n":
            x = int(input())
            print(directFriends(x))
        case "f":
            x = int(input())
            print(friendsOfFriends(x))
        case "s":
            x = int(input())
            y = int(input())
            findDistance(x,y,0)
            if len(Solutions)>0:
                print(min(Solutions))
            else:
                print("Not connected")
            SearchTiles = {}
            Solutions = []
        case "q":
            break



    
        