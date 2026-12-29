# Return only even numbers, preserving original order.
a = [5, 2, 7, 8, 0]
res = []
for i in a:
    if i % 2 == 0:
        res.append(i)
print(res)