a = set()
f = []
t = 3
plist = []
def solve(n, arr):
    # print(arr)
    if n == len(arr)-1:
        a.add(hash("".join(arr)))
    else:
        for i in range(n,len(arr)):
            arr = swap(arr,i,n)
            solve(n+1,arr)
            arr = swap(arr,i,n)

def swap(arr,x,y):
    temp = arr[x]
    arr[x] = arr[y]
    arr[y] = temp
    return arr

n = input()
m = input()
o = 0

solve(0,list(n))

for i in range(len(m)-len(n)):
    if hash(m[i:i+3]) in a:
        o+=1
print(o)

