sentence = "python is easy and python is powerful"
sentence += " "
start = 0
res = {}
for i in range(0,len(sentence)):
    if sentence[i]==" ":
        word = sentence[start:i].lower()
        if word not in res:
            res[word] = 1
        else:
            res[word] += 1
        start = i+1
print(res)
maxFrequency = 0
for i in res:
    if res[i] > maxFrequency:
        maxFrequency = res[i]
for i in res:
    if res[i] == maxFrequency:
        print(i)
        break
