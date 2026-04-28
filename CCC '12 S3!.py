num_map = {}
for _ in range(int(input())):
    reading = int(input())
    if reading in num_map.keys():
        num_map[reading] += 1
    else:
        num_map[reading] = 1

highest_reading = None
second_reading = None
highest_list = []
second_list = []

for num in num_map.keys():
    if highest_reading == None:
        highest_reading = num_map[num]
        highest_list.append(num)

    elif second_reading == None and num_map[num] < highest_reading:
        second_reading = num_map[num]
        second_list.append(num)

    elif num_map[num] > highest_reading:
        second_reading = highest_reading
        highest_reading = num_map[num]
        second_list = highest_list
        highest_list = [num]

    elif num_map[num] == highest_reading:
        highest_list.append(num)

    elif num_map[num] == second_reading:
        second_list.append(num)

if len(highest_list) > 1:
    print(abs(min(highest_list)-max(highest_list)))
else:
    if len(second_list) > 1:
        min_num = min(second_list)
        max_num = max(second_list)
        s1 = abs(min_num-highest_list[0])
        s2 = abs(max_num-highest_list[0])
        s3 = abs(highest_list[0]-max_num)
        s4 = abs(highest_list[0]-min_num)
        print(max(s1,s2,s3,s4))
        
    else:
        print(abs(second_list[0]-highest_list[0]))



