n = int(input())


speedRecords = []

for i in range(n):
    time,position = map(int,input().split())
    speedRecords.append((time,position))

speedRecords.sort(key = lambda x: x[0])


topSpeed = 0
for i in range(1,len(speedRecords)):
    time = speedRecords[i][0]-speedRecords[i-1][0]
    displacement = abs(speedRecords[i][1]-speedRecords[i-1][1])
    speed = displacement/time
    if speed > topSpeed:
        topSpeed = speed


print(topSpeed)
