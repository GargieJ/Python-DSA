# Return elements appearing exactly once, preserving order.
a = [4, 1, 4, 2, 3, 2]
b = {}
unique = []
for i in a:
    b[i] = b.get(i,0) + 1

for i in a:
    if b[i] == 1:
        unique.append(i)
print(unique)



