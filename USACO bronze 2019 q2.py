def solve():
    N = int(input())
    l = [int(i) for i in input().split()]
    c = 0
    for i in range(N):
        if l == sorted(l):
            break
        elif l[0] == N:
            popped = l.pop(0)
            l.append(popped)
        else:
            popped = l.pop(0)
            if l[-1] == N:
                for i in range(len(l)-2,-1,-1):
                    if l[i] < popped:
                        l.insert(i+1,popped)
                        break
            else:
                for i in range(len(l)-1,l.index(N)-1,-1):
                    if l[i] < popped or l[i] == N:
                        l.insert(i+1,popped)
                        break
        c+=1


    print(c)


solve()