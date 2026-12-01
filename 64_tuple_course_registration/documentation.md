# Case Study 64: Tuple-Based Course Registration Validation

Assignment item 64 | Concepts: tuples, lists, loops, conditionals, tuple unpacking

## Problem statement

Validate course registration tuples, flag duplicate roll numbers, and reject a prohibited course combination.

## Objectives

Represent records as tuples; unpack tuple fields; track duplicate IDs; check a course-pair rule.

## Assumptions

Record format is (roll, course1, course2). CS101 and CS102 cannot be paired. Sample data is fixed.

## Algorithm

Loop through records, unpack fields, check roll against seen list, then check prohibited course pair and report.

## Flowchart (text form)

START -> registration tuples -> unpack record -> duplicate roll check -> course combination check -> report -> END

## Pseudocode

seen = empty list
FOR each (roll, first, second) tuple
  IF roll in seen: duplicate error ELSE append roll
  IF forbidden pair: combination error
  ELSE report valid when no duplicate

## Python source code

registrations = [(101, "CS101", "MA101"),
                 (102, "CS101", "CS102"),
                 (101, "PH101", "MA101")]
seen = []
for registration in registrations:
    roll, first, second = registration
    print("Roll", roll, "courses:", first, second)
    duplicate = roll in seen
    if duplicate:
        print("Error: duplicate roll number.")
    else:
        seen.append(roll)
    if first == "CS101" and second == "CS102":
        print("Error: CS101 and CS102 cannot be combined.")
    elif not duplicate:
        print("Registration valid.")

## Test cases

Test 1: Embedded sample records

Input: (no input; use built-in tuple records)

Actual captured output:

Roll 101 courses: CS101 MA101
Registration valid.
Roll 102 courses: CS101 CS102
Error: CS101 and CS102 cannot be combined.
Roll 101 courses: PH101 MA101
Error: duplicate roll number.

Output image: test_1_output_capture.png

Test 2: Unique valid record

Input: (replace third record with (103, CS101, MA101))

Actual captured output:

Roll 101 courses: CS101 MA101
Registration valid.
Roll 102 courses: CS101 CS102
Error: CS101 and CS102 cannot be combined.
Roll 103 courses: CS101 MA101
Registration valid.

Output image: test_2_output_capture.png

## Conclusion

The tested program applies the stated rules and prints the required result.

Output images are rendered from actual captured program transcripts, not native screenshots of a terminal window.
