# Case Study 27: Advanced Numeric Pattern Generator

Assignment item 27 | Concepts: nested loops, conditionals, strings, pattern generation

## Problem statement

Print a centered symmetric numeric diamond for valid odd widths from 1 to 9.

## Objectives

Validate dimensions; generate upper and lower halves; use nested repetition and spacing to align output.

## Assumptions

Width is an odd integer in 1..9. Each row repeats its row number as a digit string.

## Algorithm

Read width. Reject even or out-of-range input. Iterate odd row widths upward, then downward. Print leading spaces and repeated digit.

## Flowchart (text form)

START -> read width -> valid odd 1..9? no: message; yes: upper rows then lower rows -> END

## Pseudocode

READ width
IF invalid: print error
ELSE FOR odd row=1..width then width-2..1
  spaces=(width-row)//2
  PRINT spaces + digit(row) repeated row times

## Python source code

width = int(input("Odd width 1 to 9: "))
if width < 1 or width > 9 or width % 2 == 0:
    print("Invalid width. Enter an odd number from 1 to 9.")
else:
    for row in range(1, width + 1, 2):
        spaces = (width - row) // 2
        print(" " * spaces + str(row) * row)
    for row in range(width - 2, 0, -2):
        spaces = (width - row) // 2
        print(" " * spaces + str(row) * row)

## Test cases

Test 1: Valid width

Input: 3

Actual captured output:

Odd width 1 to 9: 3
 1
333
 1

Output image: test_1_output_capture.png

Test 2: Invalid even width

Input: 4

Actual captured output:

Odd width 1 to 9: 4
Invalid width. Enter an odd number from 1 to 9.

Output image: test_2_output_capture.png

## Conclusion

The tested program applies the stated rules and prints the required result.

Output images are rendered from actual captured program transcripts, not native screenshots of a terminal window.
