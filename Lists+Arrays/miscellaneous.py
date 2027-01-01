#positives, negatives and zeroes in order
a =[-2,0,3,-1,0,8]
pos = 0; neg = 0; zeroes = 0
for i in a:
    if i > 0:
        pos += 1
    elif i < 0:
        neg += 1
    else:
        zeroes += 1
res = (pos, neg, zeroes)
print(res)

# Split a list into two halves; put the middle element in the second half when length is odd.
x = [1,2,3,4,5]

half = int(len(x)/2)
a = x[0:half]
b = x[half:len(x)]

res = (a, b)
print(res)

# length of each word in a list
given = ["AI","Python",""]
ans = []
for word in given:
    ans.append(len(word))
print(ans)

# Return a descending sorted copy without modifying the original.
og = [9,1,4,4,2]
copy = sorted(og)
copy = copy[::-1]
print(copy)
print(og)

# Replace each negative number with zero and leave other values unchanged.
l = [-3,4,0,-1,7]; m = []
for i in l:
    if i < 0:
        m.append(0)
    else:
        m.append(i)
print(m)