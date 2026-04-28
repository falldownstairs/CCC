from collections import deque
favouriteTeam = int(input())
G = int(input())
teams = [0,0,0,0]
teamwins = 0
q = [False,False,False,False,False,False]
# aVb
# aVc
# aVd
# bVc
# bVd
# cVd
for _ in range(G):
    line = [int(i) for i in input().split()]
    if line[2]>line[3]:
        teams[line[0]-1] += 3
    elif line[3]>line[2]:
        teams[line[1]-1] += 3
    else:
        teams[line[0]-1] += 1
        teams[line[1]-1] += 1
    teamscompeting = [line[0],line[1]]

    if 1 in teamscompeting and 2 in teamscompeting:
        q[0] = True
    elif 1 in teamscompeting and 3 in teamscompeting:
        q[1] = True
    elif 1 in teamscompeting and 4 in teamscompeting:
        q[2] = True
    elif 2 in teamscompeting and 3 in teamscompeting:
        q[3] = True
    elif 2 in teamscompeting and 4 in teamscompeting:
        q[4] = True
    elif 3 in teamscompeting and 4 in teamscompeting:
        q[5] = True


def emulateGames(A,B,C,D,gamesleft,gamesPlayed):
    # print(gamesleft)
    # print(gamesPlayed)
    global teamwins
    if gamesleft == 0:
        teams = [A,B,C,D]
        if teams.pop(favouriteTeam-1) > max(teams):
            teamwins+=1
        return None

    elif gamesPlayed[0] == False:
        # gamesPlayed[0] = True
        queue.append([A+3,B,C,D,gamesleft-1,gamesPlayed])
        queue.append([A,B+3,C,D,gamesleft-1,gamesPlayed])
        queue.append([A+1,B+1,C,D,gamesleft-1,gamesPlayed])
        return 0

    elif gamesPlayed[1] == False:
        # gamesPlayed[1] = True
        queue.append([A+3,B,C,D,gamesleft-1,gamesPlayed])
        queue.append([A,B,C+3,D,gamesleft-1,gamesPlayed])
        queue.append([A+1,B,C+1,D,gamesleft-1,gamesPlayed])
        return 1

    elif gamesPlayed[2] == False:
        # gamesPlayed[2] = True
        queue.append([A+3,B,C,D,gamesleft-1,gamesPlayed])
        # print([A+3,B,C,D,gamesleft-1,gamesPlayed])
        queue.append([A,B,C,D+3,gamesleft-1,gamesPlayed])
        # print([A,B,C,D+3,gamesleft-1,gamesPlayed])
        queue.append([A+1,B,C,D+3,gamesleft-1,gamesPlayed])
        # print([A+1,B,C,D+3,gamesleft-1,gamesPlayed])
        return 2

    elif gamesPlayed[3] == False:
        # gamesPlayed[3] = True
        queue.append([A,B,C+3,D,gamesleft-1,gamesPlayed])
        # print([A,B,C+3,D,gamesleft-1,gamesPlayed])
        queue.append([A,B+3,C,D,gamesleft-1,gamesPlayed])
        # print([A,B+3,C,D,gamesleft-1,gamesPlayed])
        queue.append([A,B+1,C+1,D,gamesleft-1,gamesPlayed])
        # print([A,B+1,C+1,D,gamesleft-1,gamesPlayed])
        return 3

    elif gamesPlayed[4] == False:
        # gamesPlayed[4] = True
        queue.append([A,B,C,D+3,gamesleft-1,gamesPlayed])
        queue.append([A,B+3,C,D,gamesleft-1,gamesPlayed])
        queue.append([A,B+1,C,D+1,gamesleft-1,gamesPlayed])
        return 4

    elif gamesPlayed[5] == False:
        # gamesPlayed[5] = True
        queue.append([A,B,C+3,D,gamesleft-1,gamesPlayed])
        queue.append([A,B,C,D+3,gamesleft-1,gamesPlayed])
        queue.append([A,B,C+1,D+1,gamesleft-1,gamesPlayed])
        return 5


queue = deque()

queue.append([teams[0],teams[1],teams[2],teams[3],6-G,q])


while True:
    if len(queue)<1:
        break
    else:
        val = None
        for _ in range(len(queue)):
            items = queue.popleft()
            print(items)
            val = emulateGames(items[0],items[1],items[2],items[3],items[4],items[5])
        if val is not None:
            q[val] = True


print(teamwins)