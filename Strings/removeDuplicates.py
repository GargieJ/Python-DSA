word = 'appple'
unique = list(set(word))
word1 = ''.join(unique)
print("set doesnt follow orders:",word)

#logical
unique_chars = []
for char in word:
    if char not in unique_chars:
        unique_chars.append(char)
word2 = ''.join(unique_chars)
print(word2)

#built-in
word3 = ''.join(dict.fromkeys(word))
print(word3)
