# Return both the main and secondary diagonals of a square matrix as two lists, in top-to-bottom row order.
d = [[1,2,3],[4,5,6],[7,8,9]]
size = len(d[0])
final  = []
temp = []
for i in range(size):
    for j in range(size):
        if i==j :
            temp.append(d[i][j])
final.append(temp)
temp = []
for i in range(size):
    for j in range(size):
        if i==j :
            temp.append(d[i][j])
        elif (i == 1 and j == size - 1) or (j == 1 and i == size - 1):
            temp.append(d[i][j])
final.append(temp)   
print(final)


    
