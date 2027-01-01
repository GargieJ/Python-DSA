items=[1,2]; value=3; b=[3,4]
items.append(value)
print(items)
items.extend(b)
print(items)
items.insert(1,20)
print(items)
items.remove(3)
print(items)
print(items.pop())
x = items.copy()
x.append(99)
print(items)
print(x)
target = 99
for i in range(len(x)):
    if x[i] == target:
        print(i)
        break
else:
    print(-1)
print(x)


