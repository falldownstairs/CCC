N,M = map(int,input().split())

instructions = list(input())
maxCapacities = [int(i) for i in input().split()]
cows = maxCapacities

print(instructions)

for i in instructions:
    print(cows)
    if i == "R":
        for i in range(len(cows)-1):
            cows[i] -= 1
            if cows[i-1]> maxCapacities[i+1]:
                pass
            else:
                cows[i+1] += 1
        if cows[-1]> maxCapacities[-1]:
            pass
        else:
            cows[-1] += 1
    else:
        for i in range(len(cows)-1,-1,-1):
            cows[i] -= 1
            if cows[i-1] > maxCapacities[i-1]:
                pass
            else:
                cows[i-1] += 1



print(sum(cows))



