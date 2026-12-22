word = 'rraabbcde'

for i in word:
    if word.count(i) == 1:
        print(i)
        break

#2
text = "programming"
unique =""
repeaters = ""
for i in text:
    if i not in unique:
        unique+=i
    else:
        repeaters+=i
for i in text:
    if i not in repeaters:
        print(i)
        break
