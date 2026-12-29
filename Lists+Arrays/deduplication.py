#Remove duplicates while preserving first occurrence order.
a = [3, 1, 3, 2, 1]
seen = set()
res = []
for i in a:
    if i not in seen:
        seen.add(i)
        res.append(i)
print(res)

