word = "2380g1"
for i in word:
    if i not in "0123456789":
        print("false")
        break
else:
    print("true")
#built in
for i in word:
    if not i.isdigit():
        print("false")
        break
else:
    print("true")