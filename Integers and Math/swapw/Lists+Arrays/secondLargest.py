#built-in
a = [12]
#res = sorted(set(a))[-2]
#print(res)

#logical
temp = [float('-inf')]
max1 = max(a)
for i in a:
    if i != max1:
        temp.append(i)
print(max(temp))
#3
max1 = float('-inf')
max2 = float('-inf')
baseCase = False
if len(set(a))==1:
    print("not sufficient distinct elements")
    baseCase = True
if not baseCase:
    for i in a:
        if i>max1 :
            max2=max1
            max1=i
        elif i<max1 and i>max2:
            max2=i
    else:
        print(max2)

#4
numbers = [1, 2, 3, 4, 5, 6, 7, 6, 8, 9, 10]

max1 = float('-inf')
max2 = float('-inf')

for i in numbers:
    if i > max1:
        max2 = max1
        max1 = i
    elif i > max2 and i < max1:
        max2 = i

if max2 == float('-inf'):
    print("Not sufficient distinct elements")
else:
    print(max2)


