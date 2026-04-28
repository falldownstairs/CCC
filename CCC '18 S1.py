N = int(input())
villages = []
for i in range(N):
    villages.append(int(input()))

neighborhoods = []
differences = []

villages.sort()
print(villages)
prevpos = 0
for i in range(1,len(villages)):
    neighborhoods.append((villages[i]-villages[i-1])/2 + villages[i-1])
for i in range(1,len(neighborhoods)):
    differences.append(neighborhoods[i]-neighborhoods[i-1])


print(min(differences))

