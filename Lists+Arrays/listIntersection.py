# Return shared elements once, preserving order from the first list.
a=[3, 1, 3, 2]; b=[2, 3, 9]
res = []
for i in a:
    if i in b and i not in res:
        res.append(i)
print(res)

#optimised --> use sets instead of lists