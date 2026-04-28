N = int(input())
l = []
for _ in range(N):
    l.append([int(i) for i in input().split()])

l.sort(key=lambda x: x[0])


c = int(l[-1][0]/2)

def findTime(c):
    t = 0
    for i in range(len(l)):
        pos = l[i][0]
        spd = l[i][1]
        d = l[i][2]
        if int(abs(c-pos)) <= d:
            pass
        else:
            t+= int((abs(c-pos)-d)*spd)
    return t

if N == 1:
    print(0)
else:
    diviser = c
    while True:
        time = 0
        curr = findTime(c)
        plus = findTime(c+1)
        minus = findTime(c-1)
        if (curr < plus and curr < minus) or (curr == plus and curr < minus) or (curr == minus and curr < plus):
            output = curr
            break
        if plus == curr == minus:
            output = curr
            break
        if minus > curr > plus or minus == curr > plus:
            diviser = int(diviser/2)
            c += diviser +1
        if minus < curr < plus or plus == curr > minus:
            diviser = int(diviser/2)
            c -= diviser +1

    print(output)