a = "apple"
b = "plea"
common = ""
for i in a:
    if i in common:
        continue
    elif i in b:
        common += i
    
print(common)