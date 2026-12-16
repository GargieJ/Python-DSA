size = 7
series = [0,1]
for i in range (2,size):
    series.append(series[i-2]+series[i-1])
print(series)