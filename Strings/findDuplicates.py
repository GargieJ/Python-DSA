word = 'engineering'
#logical
duplicates = []
count = 0
for i in word:
    if i not in duplicates:
        duplicates.append(i)
    else:
        count+=1
print(count)
#built-in - SET CONVERSION
duplications = len(word)-len(set(word))
print(duplications)

