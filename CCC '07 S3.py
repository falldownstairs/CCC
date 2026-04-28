connection_dictionary = {}

def search(friend1, friend2):
    while True:
        if connections[friend1] == friend2:
            connection_dictionary[friend1] = [friend2]
            return f"Yes {counter}"
        elif friend1 in searched_people:
            return "No"
        else:
            counter +=1
            searched_people.append(friend1)
            friend1 = connections[friend1]


connections = {}

num_connections = int(input())

for i in range(num_connections):
    line_input = [int(i) for i in input().split()]
    f1 = line_input[0]
    f2 = line_input[1]
    connections[f1] = f2
while True:
    line_input = [int(i) for i in input().split()]
    c1 = line_input[0]
    c2 = line_input[1]
    if c1 == 0 and c2 == 0:
        break
    searched_people = []
    print(search(c1,c2))
    

