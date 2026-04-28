def solve():
    p1 = 0
    p2 = 0
    p3 = 0
    l1 = [1,0,0]
    l2 = [0,1,0]
    l3 = [0,0,1]
    N = int(input())
    for _ in range(N):
        a,b,g = map(int,(input().split()))
        temp = l1[a-1]
        l1[a-1] = l1[b-1]
        l1[b-1] = temp
        if l1[g-1] == 1:
            p1 += 1
        temp = l2[a-1]
        l2[a-1] = l2[b-1]
        l2[b-1] = temp
        if l2[g-1] == 1:
            p2 += 1
        temp = l3[a-1]
        l3[a-1] = l3[b-1]
        l3[b-1] = temp
        if l3[g-1] == 1:
            p3 += 1
    print(max(p1,p2,p3))

solve()

