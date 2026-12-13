name = 'Gargie'
print(type(name))
print(len(name))
# REVERSING A STRING

#inbuilt
name = name[::-1]
print(name[::-1])

#logic-based-1
word = 'python'
reversed = ""
for i in range(1,len(word)+1): #1 2 3 4 5 6 --> index : 0 1 2 3 4 5
  reversed+=word[len(word)-i]
print("reversed1:",reversed)

#logic-based 2
rev = ""
for i in range(len(word)-1,-1,-1):
  rev+=word[i]
print("reversed2:",rev)
