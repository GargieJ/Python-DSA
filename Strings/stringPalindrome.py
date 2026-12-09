word1 = "Gargie"
word2 = "madam"
#inbuilt:
if word1 == word1[::-1]:
    print(word1, "is a palindrome")
else:
    print(word1, "is not a palindrome")
#logic-based:
rev = ""
for i in range(len(word2)-1,-1,-1):
  rev+=word2[i]
if (word2==rev):
  print(word2,"is a palindrome!")
else:
  print(word2,"is not a palindrome!")