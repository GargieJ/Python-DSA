a = [1, 2, 3, 4, 5, 6]
oddFlag = True
res = []
for i in a:
    if oddFlag:
        res.append(i)
        oddFlag = False
    else:
        oddFlag = True
print(res)

#2
res2 = []
for i, value in enumerate(a):
    if i%2==0:
        res2.append(value)
print(res2)

#3
print(a[::2])