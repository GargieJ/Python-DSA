#logical
year = 2027
if (year%4 == 0 and year%100 != 0) or (year%400 == 0):
    print("true")
else:
    print("false")

#built-in
import calendar
if calendar.isleap(year):
    print("true")
else:
    print("false")