# Return min and max without using min() or max(). Assume non-empty input.
a = [-3, 1, 7, 0]
min = float('inf')
max = float('-inf')
for i in a:
    if i<min:
        min = i
    if i>max:
        max = i
print(min, max)
