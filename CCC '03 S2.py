vowels = ["a","e","i","o","u","A","E","I","O","U"]
N = int(input())

def lastsyllable(n):
    n = n.split()[-1]
    n = n.lower()
    for i in range(1,len(n)):
        if n[-i] in vowels:
            return n[(len(n))-i:]
    return n
        
        

        

for i in range(N):
    lastsyllables = []
    for i in range(4):
        lastsyllables.append(lastsyllable(input()))
    if lastsyllables[0] == lastsyllables[1] == lastsyllables[2] == lastsyllables[3]:
        print("perfect")
    elif lastsyllables[0] == lastsyllables[1] and lastsyllables[2] == lastsyllables[3]:
        print("even")
    elif lastsyllables[0] == lastsyllables[2] and lastsyllables[1] == lastsyllables[3]:
        print("cross")
    elif lastsyllables[0] == lastsyllables[3] and lastsyllables[1] == lastsyllables[2]:
        print("shell")
    else:
        print("free")




        

