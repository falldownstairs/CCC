def findTensorProduct(arr1,arr2):
    output = []
    for arr in arr1:
        rowtensor = multi(arr,arr2)
        for i in rowtensor:
            output.append(i)
    return output

    
def multi(a1,a2):
    output = [[0 for i in range(len(a1)*len(a2[0]))] for i in range(len(a2))]
    #a1 is a single array, a2 is a matrix
    for n in range(len(a1)):
        for i in range(len(a2)):
            for j in range(len(a2[i])):
                try:    
                    output[i][j+(n*len(a2[0]))] = a2[i][j] * a1[n]
                except IndexError:
                    continue
    return output

def multiplyAll():
    #contains all steps to obtain final tensor product
    currArray = []
    N = int(input())
    rows = int(input().split()[0])
    for i in range(rows):
        currArray.append([int(i) for i in (input().split())])

    for i in range(N-1):
        tempArr = []
        rows = int(input().split()[0])
        for i in range(rows):
            tempArr.append([int(i) for i in (input().split())])
        currArray = findTensorProduct(currArray,tempArr)
    return currArray

finalproduct = multiplyAll()

minelement = finalproduct[0][0]
maxelement = finalproduct[0][0]
minrow = sum(finalproduct[0])
maxrow = sum(finalproduct[0])
for array in finalproduct:
    minelement = min(minelement,min(array))
    maxelement = max(maxelement,max(array))
    minrow = min(minrow,sum(array))
    maxrow = max(maxrow,sum(array))

mincol = None
maxcol = None
                   
for i in range(len(finalproduct)):
    currarray = []
    for j in range(len(finalproduct[0])):
        try:    
            currarray.append(finalproduct[j][i])   
        except IndexError:
            continue
        
    currsum = sum(currarray)
    if mincol == None:
        mincol = currsum
    if maxcol == None:
        maxcol = currsum
    mincol = min(mincol, currsum)
    maxcol = max(maxcol, currsum)
print(maxelement)
print(minelement)
print(maxrow)
print(minrow)
print(maxcol)
print(mincol)


    





