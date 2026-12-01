students = ["Asha", "Ravi", "Meena"]
subjects = ["Python", "Maths", "Physics"]
marks = [[78, 82, 69], [91, 74, 88], [55, 61, 48]]
totals = []
for row in range(3):
    total = 0
    for column in range(3):
        total = total + marks[row][column]
    totals.append(total)
    print(students[row], "total:", total)
highest = max(totals)
print("Top student(s):")
for row in range(3):
    if totals[row] == highest:
        print(students[row], "with", highest)
for column in range(3):
    total = 0
    for row in range(3):
        total = total + marks[row][column]
    average = total / 3
    print(subjects[column], "average:", round(average, 2))
    if average < 50:
        print("Low average subject:", subjects[column])
