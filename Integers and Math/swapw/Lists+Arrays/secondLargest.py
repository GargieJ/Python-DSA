#built-in
a = [4,6,2,6,8,3,4,6]
res = sorted(set(a))[-2]
print(res)

#logical
temp = [float('-inf')]
max1 = max(a)
for i in a:
    if i != max1:
        temp.append(i)
print(max(temp))