words = ["apple", "banana", "apple", "orange", "banana", "apple", "grape"]
freq = {}
for word in words:
    if word in freq:
        freq[word]+=1
    else:
        freq[word] = 1
print(freq)
