a = [1, 2, 3, 4, 5, 6, 7]
n = 3
l = len(a) #7
#a = [5,6,7,1,2,3,4]
res = a
for i in range(0,l):
    if i<=n:
        res[i+n] = a[i]
    else:
        res[l-n-i] = a[i]  

print(res)