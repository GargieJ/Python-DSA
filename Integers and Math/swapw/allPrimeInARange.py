myrange = 4
primes = []
for i in range(2,myrange):
    for j in range(2,i):
        if i%j==0:
            break
    else:
        primes.append(i)    
print(primes)