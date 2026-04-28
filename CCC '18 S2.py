import copy
n = int(input())
sunflowers = []
for i in range(n):
    sunflowers.append([int(i) for i in input().split()])


def rotatecheck(n,sunflowers):
    arr = copy.deepcopy(sunflowers)
    arr1 = copy.deepcopy(sunflowers)
    for i in range(4):
        okay = True
        for i in range(1,n):
            for j in range(1,n):
                if arr[i][j-1] > arr[i][j]:
                    okay = False
        for i in range(1,n):
            for j in range(1,n):
                if arr[j-1][i] > arr[j][i]:
                    okay = False
        if okay:
            return arr
        else:
            for i in range(n):
                for j in range(n):
                    arr[i][j] = arr1[n-1-j][i]
            arr1 = copy.deepcopy(arr)
        
for i in rotatecheck(n,sunflowers):
    output = str(i[0])
    for j in range(1,len(i)):
        output += f" {i[j]}"
    print(output)
    
