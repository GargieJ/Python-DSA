#Count occurrences of the target without using count().
a = [2, 5, 2, 3, 2]; target=2
count = 0
for i in a:
    if i==target:
        count += 1
print(count)
