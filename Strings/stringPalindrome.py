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

#logic-based-2
left = 0
right= len(word2)-1
while left<right:
   if word2[left]!=word2[right]:
      print(word2,"is not a palindrome!")
      break
   left+=1
   right-=1
else:
   print(word2,"is a palindrome!")