#1
list = ['one','two','three']
list2 = []
for i in range (len(list)-1, -1, -1):
    list2.append(list[i])
print(list2)

#2
res = list[::-1]
print(res)