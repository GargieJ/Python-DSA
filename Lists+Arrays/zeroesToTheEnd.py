# Move all zeroes to the end while keeping the order of nonzero values.
# USING A NEW LIST
a =[0, 3, 0, 1, 4] #[3, 3, 0, 1, 4]
b = []
count = 0
for i in a:
    if i == 0:
        count += 1
    else:
        b.append(i)
for i in range(count):
    b.append(0)
print(b)


