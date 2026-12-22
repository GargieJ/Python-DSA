#does not preserve the order
numbers = [3, 4, 6, 2, 6, 8, 9, 4, 4, 0]
#[0,2,3,4,4,4,6,6,8,9]
dupes = []
numbers = sorted(numbers)
for i in range(0,len(numbers)):
    if i>0:
        if numbers[i]==numbers[i-1] and numbers[i] not in dupes:
            dupes.append(numbers[i])
print(dupes)

#preserves the order
unique = []
dupes1 = []
for i in numbers:
    if i not in unique:
        unique.append(i)
    elif i not in dupes1:
        dupes1.append(i)
print(dupes1)


