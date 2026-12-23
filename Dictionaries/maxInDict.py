students = [
    {"name": "A", "marks": 85},
    {"name": "B", "marks": 92},
    {"name": "C", "marks": 78},
    {"name": "D", "marks": 92},
    {"name": "E", "marks": 88}
]
max_marks = 0
for i in students:
      if i["marks"]>max_marks:
            max_marks = i["marks"]
for i in students:
      if i["marks"]==max_marks:
            print(i["name"])
