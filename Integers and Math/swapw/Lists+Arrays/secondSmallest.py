a = [2,5,8,2,3,7,8]
print(sorted(set(a))[1])

#logical
min1 = min(a)
temp = [float('inf')]
for i in a:
    if i != min1:
        temp.append(i)
print(min(temp))