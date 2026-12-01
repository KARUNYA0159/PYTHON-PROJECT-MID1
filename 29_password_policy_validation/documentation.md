# Case Study 29: Password Policy Validation Engine

Assignment item 29 | Concepts: strings, loops, conditionals, booleans

## Problem statement

Check a sample password for minimum length, uppercase, lowercase, digit, and prohibited spaces.

## Objectives

Scan each character; track required categories; report every failed condition; classify the sample.

## Assumptions

Minimum length 8. Require upper/lowercase and digit; spaces are prohibited. Classroom validation only.

## Algorithm

Read password. Initialize category flags. Scan characters and update flags. Check each rule, print failures, and report valid or invalid.

## Flowchart (text form)

START -> read text -> scan characters updating flags -> check length/categories/spaces -> report all failures -> END

## Pseudocode

Set category flags false
FOR each character: set matching flags
Check length, uppercase, lowercase, digit, spaces
Print each failed rule; print overall result

## Python source code

password = input("Sample password: ")
upper = False
lower = False
digit = False
space = False
for character in password:
    if character >= "A" and character <= "Z":
        upper = True
    if character >= "a" and character <= "z":
        lower = True
    if character >= "0" and character <= "9":
        digit = True
    if character == " ":
        space = True
valid = True
if len(password) < 8:
    print("Fail: minimum length is 8.")
    valid = False
if not upper:
    print("Fail: include uppercase.")
    valid = False
if not lower:
    print("Fail: include lowercase.")
    valid = False
if not digit:
    print("Fail: include a digit.")
    valid = False
if space:
    print("Fail: spaces are not allowed.")
    valid = False
if valid:
    print("Password meets the classroom policy.")
else:
    print("Password does not meet the policy.")

## Test cases

Test 1: All rules pass

Input: Campus123

Actual captured output:

Sample password: Campus123
Password meets the classroom policy.

Output image: test_1_output_capture.png

Test 2: Multiple failures

Input: short pass

Actual captured output:

Sample password: short pass
Fail: include uppercase.
Fail: include a digit.
Fail: spaces are not allowed.
Password does not meet the policy.

Output image: test_2_output_capture.png

## Conclusion

The tested program applies the stated rules and prints the required result.

Output images are rendered from actual captured program transcripts, not native screenshots of a terminal window.
