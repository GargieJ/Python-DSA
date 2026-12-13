#built-in
word1 = 'listen'
word2 = 'silent'

print((sorted(word1))==(sorted(word2)))

#logical
if len(word1) != len(word2):
    print(False)
else:
    for ch in word1:
        if ch not in word2:
            print(False)
            break
    else:
        print(True)

