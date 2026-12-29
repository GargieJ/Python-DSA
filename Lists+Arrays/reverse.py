# Return a reversed copy without changing the original list.
a = [1, 2, 3, 4]
c = a[::-1]
print(c)
 #2
d = list(reversed(a))
print(d)

e = a.reverse()
print(list(e))

print("a now :",a)

