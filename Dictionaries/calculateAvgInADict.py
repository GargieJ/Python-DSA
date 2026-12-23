employees = [
    {"name": "A", "department": "IT", "salary": 50000},
    {"name": "B", "department": "HR", "salary": 40000},
    {"name": "C", "department": "IT", "salary": 60000},
    {"name": "D", "department": "HR", "salary": 45000},
    {"name": "E", "department": "Finance", "salary": 55000},
    {"name": "F", "department": "IT", "salary": 70000}
]
res = {}
ans = {}
for i in employees:
    if i["department"] not in res:
        res[i["department"]] = i["salary"]
        res["count"] = 1
    else:
        res[i["department"]] += i["salary"]
        res["count"] += 1

for i in employees:
    ans[i["department"]] = res[i["department"]]/res["count"]

print(ans)
