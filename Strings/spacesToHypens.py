word = "the sun is a star"
res = ""
for i in word:
    if i == " ":
        res+="-"
    else:
        res+=i
print(res)
#inbuilt
word = word.replace(" ","-")
print(word)