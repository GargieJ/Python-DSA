list = [3,4,6,2,6,8,9,4,4,4,0]
#1 
temp = []
res = []
for i in list:
    if i not in temp:
        temp.append(i)
    else:
        res.append(i)
print(res)


