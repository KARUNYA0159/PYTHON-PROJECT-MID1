# Case Study 12: Attendance Recovery Computation

Assignment item 12 | Concepts: variables, arithmetic, conditionals, while loop

## Problem statement

Find the minimum number of consecutive attended classes required to reach a 75% attendance target.

## Objectives

Calculate current percentage; simulate future attendance one class at a time; stop at first qualifying percentage.

## Assumptions

Held classes > 0; attended is between zero and held; all future classes are attended; target is 75%.

## Algorithm

Read held and attended. Display current rate. While the ratio is below 75%, increment held, attended, and required count. Display result and final rate.

## Flowchart (text form)

START -> Read held and attended -> compute rate -> target reached? yes: zero; no: attend one more and repeat -> print -> END

## Pseudocode

required = 0
WHILE attended/held*100 < 75
  attended = attended + 1
  held = held + 1
  required = required + 1
PRINT required and final percentage

## Python source code

held = int(input("Classes held: "))
attended = int(input("Classes attended: "))
print("Current attendance:", round(attended / held * 100, 2), "%")
required = 0
while attended / held * 100 < 75:
    attended = attended + 1
    held = held + 1
    required = required + 1
print("Consecutive classes to attend:", required)
print("Attendance after recovery:", round(attended / held * 100, 2), "%")

## Test cases

Test 1: Already above target

Input: 20; 16

Actual captured output:

Classes held: 20
Classes attended: 16
Current attendance: 80.0 %
Consecutive classes to attend: 0
Attendance after recovery: 80.0 %

Output image: test_1_output_capture.png

Test 2: Recovery

Input: 20; 12

Actual captured output:

Classes held: 20
Classes attended: 12
Current attendance: 60.0 %
Consecutive classes to attend: 12
Attendance after recovery: 75.0 %

Output image: test_2_output_capture.png

## Conclusion

The tested program applies the stated rules and prints the required result.

Output images are rendered from actual captured program transcripts, not native screenshots of a terminal window.
