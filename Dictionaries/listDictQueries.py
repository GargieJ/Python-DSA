#1 
transactions = [
    {"user": "A", "amount": 500},
    {"user": "B", "amount": 300},
    {"user": "A", "amount": 200},
    {"user": "C", "amount": 700},
    {"user": "B", "amount": 100},
    {"user": "A", "amount": 400},
    {"user": "C", "amount": 200}
]

res = {}

for i in transactions:
    if i["user"] not in res:
        res[i["user"]] = i["amount"]
    else:
        res[i["user"]] += i["amount"]
print(res)

#2
print("#2")
orders = [
    {"order_id": 101, "customer": "A", "status": "completed", "amount": 500},
    {"order_id": 102, "customer": "B", "status": "pending", "amount": 300},
    {"order_id": 103, "customer": "A", "status": "completed", "amount": 200},
    {"order_id": 104, "customer": "C", "status": "completed", "amount": 700},
    {"order_id": 105, "customer": "B", "status": "completed", "amount": 100},
    {"order_id": 106, "customer": "A", "status": "pending", "amount": 400}
]

ans = {}
for i in orders:
    if i["status"] == "completed":
        if i["customer"] not in ans:
            ans[i["customer"]] = i["amount"]
        else:
            ans[i["customer"]] += i["amount"]
    else:
        continue
print(ans)            
