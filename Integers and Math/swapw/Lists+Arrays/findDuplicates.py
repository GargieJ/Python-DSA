list = [3,4,6,2,6,8,9,4,4,4,0]
#1 
temp = []
for i in list:
    if i not in temp:
        temp.append(i)
    else:
        print(i)
#2
from collections import Counter

items = [1, 2, 3, 1, 2, 4, 5, 6, 5]
duplicates = [item for item, count in Counter(items).items() if count > 1]

print(duplicates)  

