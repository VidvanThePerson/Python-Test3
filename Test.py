grades = {"Alice": 85, "Bob": 92, "Ryan": 78, "David": 95,"Mary":88}
total = 0
for score in grades.values():
    total += score
avg = total / len(grades)
print("Average:",avg)
score = grades.values()
highest = max(score)
lowest = min(score)
print("Highest Grade:",highest)
print("Lowest Grade:",lowest)
search = input("Enter student name: ")
if search in grades:
    print("Student:",search)
    print("Grades:", grades[search])
else:
    print("Student not found!")