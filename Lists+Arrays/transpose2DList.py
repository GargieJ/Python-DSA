# Transpose a rectangular 2D list. Assume all rows have equal length; empty input returns [].
a = [
    [1, 2],
    [3, 4],
    [5, 6],
    [7, 8]
]
if len(a) == 0:
    res = []
    print(res)
else:
    rows = len(a)
    columns = len(a[0])
    res = [] 
    
    for i in range(columns):
        temp = []
        for j in range(rows):
            temp.append(a[j][i])
            
        res.append(temp)

                     
    print(res)



