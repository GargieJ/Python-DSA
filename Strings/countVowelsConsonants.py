word = "precision@k"
c = 0
v = 0

for i in word:
    if ( i.lower() in "aeiou"):
        v+=1
    elif ( i.lower().isalnum()):
        c+=1

print("Vowels:", v)
print("Consonants:", c)

#logic based 
vowels = 0
consonants = 0
for i in word:
    if ( i in "aeiouAEIOU"):
        v+=1
    elif ( i in "bcdfghjklmnpqrstvwxyzBCDFGHJKLMNPQRSTVWXYZ"):
        c+=1

print("Vowels:", vowels)
print("Consonants:", consonants)