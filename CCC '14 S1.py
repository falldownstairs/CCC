n = int(input())

rulebreak = False

pairings = {}

r1 = [str(i) for i in input().split()]
r2 = [str(i) for i in input().split()]

for i in range(n):
    n1 = r1[i]
    n2 = r2[i]
    if n1 == n2:
        rulebreak = True
        break
    if n1 in pairings.keys():
        if pairings[n1] != n2:
            rulebreak = True
            break
    if n2 in pairings.keys():
        if pairings[n2] != n1:
            rulebreak = True
            break
    pairings[n1] = n2
    pairings[n2] = n1


if rulebreak:
    print("bad")
else:
    print("good")

