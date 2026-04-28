def findopposite(arr, n):
    total = 0
    for i in range(n//2):
        if arr[i] == arr[i + n//2]:
            total += 2
    return total
hats = []
n = int(input())
for _ in range(n):
    hats.append(int(input()))

print(findopposite(hats,n))