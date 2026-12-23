str1 = "aaa"
str2 = "aab"
d1 = {}
d2 ={}
if len(str1) != len(str2):
    print("False")
else:
    for i in str1:
        if i not in d1:
            d1[i] = 1
        else:
            d1[i] += 1
    for i in str2:
        if i not in d2:
            d2[i] = 1
        else:
            d2[i] += 1

    for i in range(0, len(str1)):
        if str1[i] not in str2 or str2[i] not in str1:
            print("false")
            break
        else:
            if d1[str1[i]] != d2[str1[i]]:
                print("false")
                break
    else:
        print("true")
#optimized
print("opt")
ans = {}
for i in str1:
    if i not in ans:
        ans[i] = 1
    else:
        ans[i] += 1
for i in str2:
    if i not in ans:
        print("false")
        break
else:
     ans[i] -= 1
     for i in ans:
         if ans[i] != 0:
            print("false")
            break
     else:
        print("true")



