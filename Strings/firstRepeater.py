word = "seaweed"
for i in word:
    if word.count(i) > 1:
        print(i)
        break

#logical
duplicates = []
for ch in word:
    if ch not in duplicates:
        duplicates.append(ch)
    else:
        print(ch)
        break
