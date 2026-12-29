# Flatten exactly one level of a list of lists.
a = [[1, 2], [], [3, 4]]
res = []
for i in a:
    for x in i:
        res.append(x)
print(res)

#2
res2 = [x for i in a for x in i]
print(res2)

#3
res3 = []
for i in a:
    res3.extend(i)
print(res3)