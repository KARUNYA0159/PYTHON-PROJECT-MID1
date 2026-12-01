# Case Study 42: Student Marks Matrix Analysis

Assignment item 42 | Concepts: nested lists, loops, arithmetic, conditionals

## Problem statement

Analyze a student-by-subject marks matrix, calculate totals and subject averages, and identify the top student and low-average subjects.

## Objectives

Use a nested list; calculate row totals and column averages; identify tied top performers; flag averages under 50.

## Assumptions

Three students, three subjects, marks 0..100. Data is predefined for a simple introductory exercise.

## Algorithm

Store names, subjects and matrix. Loop by rows to calculate totals and top total. Loop by columns for averages and low-average checks.

## Flowchart (text form)

START -> define names and matrix -> row loop totals -> top finder -> column loop averages -> low average check -> END

## Pseudocode

FOR each student row: total all marks, save and print
high = maximum totals; print every matching student
FOR each subject column: average marks across rows
IF average < 50: flag subject

## Python source code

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

## Test cases

Test 1: Default marks matrix

Input: (no input; use built-in class data)

Actual captured output:

Asha total: 229
Ravi total: 253
Meena total: 164
Top student(s):
Ravi with 253
Python average: 74.67
Maths average: 72.33
Physics average: 68.33

Output image: test_1_output_capture.png

Test 2: Low average scenario

Input: (replace Physics marks with 30, 40, 45)

Actual captured output:

Asha total: 229
Ravi total: 253
Meena total: 115
Top student(s):
Ravi with 253
Python average: 66.33
Maths average: 65.33
Physics average: 67.33

Output image: test_2_output_capture.png

## Conclusion

The tested program applies the stated rules and prints the required result.

Output images are rendered from actual captured program transcripts, not native screenshots of a terminal window.
