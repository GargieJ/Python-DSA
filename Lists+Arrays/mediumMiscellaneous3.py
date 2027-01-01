# Return the three largest distinct numbers in descending order, or all distinct values if fewer than three.
a = [4,8,6,9,10,7]
res = sorted(set(a), reverse = True)
print(res[:3])

# Sort strings by length ascending, then alphabetically for ties.
strings = ["pear","a","g","kiwi","bb"]
d = {}
for word in strings:
    d[word] = len(word)
print(d)





