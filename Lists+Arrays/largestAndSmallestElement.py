#built-in
a = [1,3,4,5,2,0]
print("max:",max(a))
print("min:",min(a))
#logical
largest = a[0]
smallest = a[0]
for i in a:
    if i > largest :
        largest = i
    if i < smallest :
        smallest = i
print("largest:",largest)
print("smallest:",smallest)
