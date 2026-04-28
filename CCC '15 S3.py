gates = [int(i) for i in range(int(input())+1)]
close = False
output = 0


def find(x):
    if gates[x] != x:
        gates[x] = find(gates[x])
    return x
def merge(x,y):
    gates[find(x)] = find[y]


for _ in range(int(input())):
    plane = int(input())
    if close:
        pass
    else:
        while gates[plane-1] != 0:
            temp = gates[plane-1]
            gates[plane-1] += 1
            plane -= temp
            if plane <= 0:
                close = True
                break

        if close == False:
            gates[plane-1] += 1

print(gates)
for i in range(len(gates)+1):
    if gates[i] != i:
        output += 1

print(output)


            
