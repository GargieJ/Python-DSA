a = "able"
b = "able"
if len(a)>len(b):
    if b in a:
        print(True)
    else:
        print(False)
elif len(b)>=len(a):
    if a in b:
        print(True)
    else:
        print(False)

