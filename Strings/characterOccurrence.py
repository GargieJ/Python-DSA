word = "apple " #--> should give 5 (including the space)
#logic based
seen =""
count = 0
for i in range(len(word)):
  if word[i] not in seen:
    count += 1
    seen += word[i]
  
print(count)

#built-in
print(len(set(word)))

#built-in-2 (dictionary style output)
from collections import Counter
print(Counter(word))