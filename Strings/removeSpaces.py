#1
word = "  hello world  "
res = word.replace(" ","") #--> removes all spaces from the string
print(res)

#2
res2 = word.strip() #--> removes leading and trailing spaces from the string
print(res2)

#3
res3 = ""
for i in word:
    if i != " ":
        res3 += i
print(res3)