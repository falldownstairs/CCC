import sys
n = int(input())

m = [int(i) for i in input().split()]

o = []

def asymmetric_value(mountains, start, length):
    asymmetric = 0
    for i in range(length//2):
        asymmetric += abs(mountains[start + i] - mountains[start + length - 1 - i])
    return asymmetric

for i in range(1,n+1):
    best_case = sys.maxsize
    curr = 0
    for j in range(n-i+1):
        curr = asymmetric_value(m,j,i)
        if curr < best_case:
            best_case = curr
        if best_case == 0:
            break
    o.append(best_case)

output = str(o[0])

for i in range(1,len(o)):
    output += f" {o[i]}"

print(output)


