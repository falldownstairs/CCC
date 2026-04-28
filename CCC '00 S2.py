n = int(input())
streams = []

for i in range(n):
    streams.append(float(input()))

command = 0
while True:
    if command == 77:
        break
    command = int(input())
    if command == 99:
        index = int(input()) - 1
        flow = int(input())
        stream = streams.pop(index)
        left = ((100-flow)/100)*stream
        right = (flow/100)*stream
        streams.insert(index, right)
        streams.insert(index, left)
    elif command == 88:
        index = int(input()) - 1
        stream = streams.pop(index+1)
        streams[index] += stream


output = ""
for i in range(len(streams)):
    streams[i] = int(streams[i])
    if i!= len(streams) - 1:
        output += str(streams[i]) + " "
    else:
        output += str(streams[i])
    
print(output)
