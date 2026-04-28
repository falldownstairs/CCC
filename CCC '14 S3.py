def solve(N):
    mt = [] #mountaintop
    b = [] #branch
    l = [0] #lake
    for _ in range(N):
        userInput = int(input())
        mt.append(userInput)
    while len(l) != N+1:
        if len(b)>0:
            if (l[-1]+1) == b[-1]:
                l.append(b.pop())
                continue
        if len(mt)>0:
            car = mt.pop()
            if (l[-1]+1) == car:
                l.append(car)
                continue
            else:
                b.append(car)
                continue
        print("N")
        return
    print("Y")
    return
            
trials = int(input())
for _ in range(trials):
    N = int(input())
    solve(N)