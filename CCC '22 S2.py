goodPairs = {}
badPairs = {}
c = 0
x = int(input())

for _ in range(x):
    n1,n2 = input().split()
    if n1 in goodPairs.keys():
        goodPairs[n1].append(n2)
    else:
        goodPairs[n1] = [n2]
    if n2 in goodPairs.keys():
        goodPairs[n1].append(n1)
    else:
        goodPairs[n2] = [n1]

y = int(input())


for _ in range(y):
    n1,n2 = input().split()
    if n1 in goodPairs.keys():
        badPairs[n1].append(n2)
    else:
        badPairs[n1] = [n2]
    if n2 in goodPairs.keys():
        badPairs[n1].append(n1)
    else:
        badPairs[n2] = [n1]
    print(goodPairs)
    print(badPairs)
g = int(input())


for _ in range(g):
    n1,n2,n3 = input().split()
    
    

    
print(c)

# goodPairs = []
# badPairs = []
# c = 0
# x = int(input())

# for _ in range(x):
#     n1,n2 = input().split()
#     goodPairs.append([n1,n2])
# y = int(input())
# for _ in range(y):
#     n1,n2 = input().split()
#     badPairs.append([n1,n2])
# g = int(input())
# for _ in range(g):
#     n = list(input().split())
#     for i in range(len(goodPairs)-1,-1,-1):
#         if (goodPairs[i][0] in n and goodPairs[i][1] not in n) or (goodPairs[i][1] in n and goodPairs[i][0] not in n):
#             goodPairs.pop(i)
#             c+=1

#     for i in range(len(badPairs)-1,-1,-1):
#         if (badPairs[i][0] in n and badPairs[i][1] in n):
#             badPairs.pop(i)
#             c+=1

    
# print(c)