def solve():
    word = input()
    rows = int(input())
    cols = int(input())
    wordsFound = 0
    wordsearch = [[i for i in input().split()] for i in range(rows)]
    for i in range(rows):
        for j in range(cols):
            wordsFound += search(i,j,word,wordsearch,None,0)
    print(wordsFound)

    

def search(y,x,word,wordsearch,dir,n,twist=False):
    if y > len(wordsearch)-1 or y < 0 or x > len(wordsearch[0])-1 or x < 0:
        return 0
    elif wordsearch[y][x] == word[n]:
        if n == len(word)-1:
            return 1
        elif dir == None:
            c = 0
            c += search(y-1,x,word,wordsearch,'n',n+1)
            c += search(y-1,x+1,word,wordsearch,'ne',n+1)
            c += search(y,x+1,word,wordsearch,'e',n+1)
            c += search(y+1,x+1,word,wordsearch,'se',n+1)
            c += search(y+1,x,word,wordsearch,'s',n+1)
            c += search(y+1,x-1,word,wordsearch,'sw',n+1)
            c += search(y,x-1,word,wordsearch,'w',n+1)
            c += search(y-1,x-1,word,wordsearch,'nw',n+1)
            return c
        else:
            c2 = 0
            match dir:
                case 'n':
                    c2 += search(y-1,x,word,wordsearch,'n',n+1,twist)
                    if twist == False:
                        c2 += search(y,x+1,word,wordsearch,'e',n+1,True)
                        c2 += search(y,x-1,word,wordsearch,'w',n+1,True)
                case 'ne':
                    c2 += search(y-1,x+1,word,wordsearch,'ne',n+1,twist)
                    if twist == False:
                        c2 += search(y-1,x-1,word,wordsearch,'nw',n+1,True)
                        c2 += search(y+1,x+1,word,wordsearch,'se',n+1,True)
                case 'e':
                    c2 += search(y,x+1,word,wordsearch,'e',n+1,twist)
                    if twist == False:
                        c2 += search(y-1,x,word,wordsearch,'n',n+1,True)
                        c2 += search(y+1,x,word,wordsearch,'s',n+1,True)
                case 'se':
                    c2 += search(y+1,x+1,word,wordsearch,'se',n+1,twist)
                    if twist == False:
                        c2 += search(y+1,x-1,word,wordsearch,'sw',n+1,True)
                        c2 += search(y-1,x+1,word,wordsearch,'ne',n+1,True)
                case 's':
                    c2 += search(y+1,x,word,wordsearch,'s',n+1,twist)
                    if twist == False:
                        c2 += search(y,x+1,word,wordsearch,'e',n+1,True)
                        c2 += search(y,x-1,word,wordsearch,'w',n+1,True)
                case 'sw':
                    c2 += search(y+1,x-1,word,wordsearch,'sw',n+1,twist)
                    if twist == False:
                        c2 += search(y+1,x+1,word,wordsearch,'se',n+1,True)  
                        c2 += search(y-1,x-1,word,wordsearch,'nw',n+1,True)                     
                case 'w':
                    c2 += search(y,x-1,word,wordsearch,'w',n+1,twist)
                    if twist == False:
                        c2 += search(y-1,x,word,wordsearch,'n',n+1,True)
                        c2 += search(y+1,x,word,wordsearch,'s',n+1,True)                     
                case 'nw':
                    c2 += search(y-1,x-1,word,wordsearch,'nw',n+1,twist)
                    if twist == False:
                        c2 += search(y-1,x+1,word,wordsearch,'ne',n+1,True)
                        c2 += search(y+1,x-1,word,wordsearch,'sw',n+1,True)
                        
            return c2

    else: 
        return 0



solve()

