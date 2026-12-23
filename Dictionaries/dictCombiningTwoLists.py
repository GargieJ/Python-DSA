keys = ["name", "age", "city", "country","dept"]
values = ["Gargie", 22, "Pune", "India","CSE"]

res = {}

for i in range(min((len(keys)),len(values))):
    res[keys[i]] = values[i]
print(res)