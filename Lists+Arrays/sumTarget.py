numbers = [2, 7, 11, 15, 3, 6]
target = 9
diff = 0
res = []
#assuming exactly one pair is present
for i in numbers:
    diff = target - i
    if diff in numbers:
        found = True
        res.append(i)
        break
else:
    print("no such pair")
if found:
    for i in range(0,len(numbers)):
        if diff in numbers:
            res.append(i)
            break
print(res)

        