word = "happy"
#1
print(word.upper())

#2
word = "happy"
new = ""
for i in word:
  if 'a' <= i <= 'z':
    new += chr(ord(i)-32)
  else:
    new +=i
print(new)
#ord function returns the ASCII value of a character 
#chr function returns the character corresponding to an ASCII value.