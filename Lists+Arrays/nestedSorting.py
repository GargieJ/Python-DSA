# Sort records descending by score, then ascending by name.
a = [("Z", 80), ("A", 80), ("B", 95)]
res = sorted(a, key = lambda x: (-x[1],x[0]))
print(res)
