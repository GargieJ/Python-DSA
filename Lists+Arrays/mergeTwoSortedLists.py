#Merge two ascending lists without sorting the combined list; keep duplicates.
a=[1, 4, 7, 10, 12, 15]; b=[2, 4, 9]
i = 0; j = 0
res = []

while i < len(a) and j < len(b):
    if a[i] < b[j]:
        res.append(a[i])
        i += 1
    else:
        res.append(b[j])
        j += 1

if len(res) < len(a) + len(b):
    for i in range(i, len(a)):
        res.append(a[i])

if len(res) < len(a) + len(b):
    for j in range(j, len(b)):
        res.append(b[j])

print(res)