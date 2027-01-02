# Return the three largest distinct numbers in descending order, or all distinct values if fewer than three.
a = [4,8,6,9,10,7]
res = sorted(set(a), reverse = True)
print(res[:3])

# Sort strings by length ascending, then alphabetically for ties.
strings = ["pear","a","g","kiwi","bb"]
result = sorted(strings, key = lambda s: (len(s), s))
print(result)

# Check if the list is nondecreasing without sorting it; empty and single-item lists are True.
l = [1,2,2,5,4]


for i in range(1,len(l)):
    if l[i] < l[i-1]:
            print(False)
            break
else:
    print(True)

# Return two lists: negative numbers first and nonnegative numbers second; preserve original order in each.
nums = [1,-2,0,-4,3]; num1 = []; num2 = []
for i in nums:
    if i < 0:
          num1.append(i)
    else:
         num2.append(i)
ans = (num1,num2)
print(ans)

# Return the sum of each inner list, including 0 for an empty inner list.
given = [[1,2],[],[5,-1,2]]; final = []
for i in given:
     total = sum(i)
     final.append(total)
print(final)

# For each occurrence in b, remove one matching occurrence from a if present. Preserve the order of surviving items.
a=[2,1,2,3,1]; b=[2,1,4]
for i in b:
     if i in a:
          a.remove(i)
print(a)

# Remove items at the given original indices. Ignore duplicate and out-of-range indices; preserve original order.
items=["a","b","c","d","e"]; indices=[1,3,3,8]; 
bad = set(indices); x = []
for i in range(0,len(items)):
     if i not in bad:
          x.append(items[i])
print(x)

# Group consecutive equal values into sublists without merging non-adjacent runs.
a = [1,1,2,2,2,1]
temp = [a[0]]; final = [] 
for i in range(1, len(a)):
    while a[i] == a[i-1]:
        temp.append(a[i])
    final.append(temp)
    temp = []
print(final)
    

          
     




