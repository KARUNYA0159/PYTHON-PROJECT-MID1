# Case Study 2: Progressive Electricity Billing

Assignment item 2 | Concepts: variables, numeric types, operators, conditionals, loops, lists

## Problem statement

Calculate three monthly electricity bills using progressive consumption slabs, a fixed charge, and a low-use rebate.

## Objectives

Apply rates progressively; use a list to store readings and bills; total monthly charges; flag a usage increase above 50%.

## Assumptions

Readings are whole units from 0 to 1000. Rates are Rs 3 for first 100, Rs 5 for next 100, and Rs 7 above 200. Add Rs 50 fixed fee; rebate 10% of energy charge at 100 units or less.

## Algorithm

Read three monthly readings. For each reading compute slab energy charge, apply rebate if eligible, add fixed fee, store and print bill. Compare adjacent readings for a rise above 50%. Print total.

## Flowchart (text form)

START -> Read 3 readings -> For each: compute progressive charge -> rebate check -> add fixed fee -> print and compare with previous -> total -> END

## Pseudocode

FOR each of 3 readings
  compute slab charge using IF / ELIF / ELSE
  IF reading <= 100: reduce energy charge by 10%
  bill = charge + 50; append bill
  IF after first month and reading > previous*1.5: flag
PRINT sum of bills

## Python source code

units = []
bills = []
for month in range(1, 4):
    units.append(int(input("Units for month " + str(month) + ": ")))
for index in range(3):
    used = units[index]
    if used <= 100:
        energy = used * 3
    elif used <= 200:
        energy = 100 * 3 + (used - 100) * 5
    else:
        energy = 100 * 3 + 100 * 5 + (used - 200) * 7
    if used <= 100:
        energy = energy * 0.90
    bill = energy + 50
    bills.append(bill)
    print("Month", index + 1, "bill: Rs", round(bill, 2))
    if index > 0 and used > units[index - 1] * 1.5:
        print("Unusual increase in month", index + 1)
print("Three-month total: Rs", round(sum(bills), 2))

## Test cases

Test 1: Low use

Input: 50; 80; 100

Actual captured output:

Units for month 1: 50
Units for month 2: 80
Units for month 3: 100
Month 1 bill: Rs 185.0
Month 2 bill: Rs 266.0
Unusual increase in month 2
Month 3 bill: Rs 320.0
Three-month total: Rs 771.0

Output image: test_1_output_capture.png

Test 2: Slab and increase

Input: 100; 150; 250

Actual captured output:

Units for month 1: 100
Units for month 2: 150
Units for month 3: 250
Month 1 bill: Rs 320.0
Month 2 bill: Rs 600
Month 3 bill: Rs 1200
Unusual increase in month 3
Three-month total: Rs 2120.0

Output image: test_2_output_capture.png

## Conclusion

The tested program applies the stated rules and prints the required result.

Output images are rendered from actual captured program transcripts, not native screenshots of a terminal window.
