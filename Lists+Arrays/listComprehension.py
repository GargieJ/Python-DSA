# Return the squares of positive integers only.
a = [-2, 0, 3, 4]
res = []
for i in a:
    if i > 0:
        res.append(i**2)
print(res)