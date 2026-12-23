#in-built
list = [1, "apple", 2, "peach", True, 2, False, 1, 2]
print(set(list))

#logical
seen =[]
for i in list:
    if i not in seen:
        seen.append(i)
print(seen)

#BEST
#uniques = list(dict.fromkeys(list))
#print(uniques)
#works with 3.7+