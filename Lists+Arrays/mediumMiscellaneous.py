# Return the running sum after each element, starting from zero.
nums = [2,-1,3,4]
total = 0; res = []
for i in nums:
    total += i
    res.append(total)
print(res)

# Return each next element minus the preceding element; return [] for fewer than two elements.
a = [10,7,12,12]; prev = a[0]; final = []
for i in range(1,len(a)):
    diff = a[i] - prev
    final.append(diff)
    prev = a[i]
print(final)

# Return all indices containing the target in ascending order.
x = items=[4,1,4,7,4]; target=4
ans = []
for i in range(len(x)):
    if x[i] == target:
        ans.append(i)
print(ans)

# Remove every element that appears in a second list; keep order and remaining duplicates.
a=[1,4,2,4,3]; b=[1,3]
for i in a:
    if i in b:
        a.remove(i)
print(a)

# Alternate items from a and b starting with a; append any leftover items in order.
a=[1,2,3]; b=["x","y","a","b","c"]
op = []
for i in range(len(a) + len(b)):
    if i < len(a):
        op.append(a[i])
    if i < len(b):
        op.append(b[i])
print(op)

# Return the median of an unsorted non-empty numeric list, averaging the middle two values for even length.
data = [8,2,5,1]
data.sort()
half = int(len(data)/2)
if len(data) % 2 != 0:
    median = half
else:
    median = (data[half] + data[half - 1])/2
print(median)

# Return the mean of each consecutive block of k items; no partial blocks. Assume valid k.
items=[2,4,6,8]; k=1 # len/k + 1
i = 0; j = i
result = []
lastWindowStart = (len(items) - k) + 1
for i in range(lastWindowStart):
    j = 0; sum = 0
    for j in range(k):
        sum += items[i+j]
        j += 1
    avg = sum/k
    result.append(avg)
print(result)

    
