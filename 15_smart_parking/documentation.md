# Case Study 15: Smart Parking Fee Management

Assignment item 15 | Concepts: variables, integer arithmetic, conditionals, strings

## Problem statement

Calculate a parking fee from entry and exit clock times, including overnight visits and charging each started hour.

## Objectives

Convert HHMM values to minutes; adjust overnight exit; round duration upward to a whole hour; select vehicle rate and apply cap.

## Assumptions

Input is valid 24-hour HHMM. Cars cost Rs 30 per started hour; bikes Rs 15. One-visit cap is Rs 300.

## Algorithm

Read vehicle type and times. Convert times to minutes. If exit precedes entry, add 1440 minutes. Round duration up by checking remainder. Multiply by rate and cap.

## Flowchart (text form)

START -> Read vehicle, entry, exit -> convert to minutes -> overnight adjustment -> charged hours -> rate and cap -> print -> END

## Pseudocode

entry = HH*60 + MM; exit = HH*60 + MM
IF exit < entry: exit += 1440
duration = exit - entry
hours = duration // 60; IF duration % 60 > 0: hours += 1
rate = 30 for car else 15; fee = MIN(hours*rate, 300)

## Python source code

vehicle = input("Vehicle C car/B bike: ").upper()
entry = int(input("Entry HHMM: "))
exit_time = int(input("Exit HHMM: "))
entry_minutes = entry // 100 * 60 + entry % 100
exit_minutes = exit_time // 100 * 60 + exit_time % 100
if exit_minutes < entry_minutes:
    exit_minutes = exit_minutes + 1440
duration = exit_minutes - entry_minutes
hours = duration // 60
if duration % 60 > 0:
    hours = hours + 1
if vehicle == "C":
    rate = 30
else:
    rate = 15
fee = hours * rate
if fee > 300:
    fee = 300
print("Charged hours:", hours)
print("Parking fee: Rs", fee)

## Test cases

Test 1: Car daytime

Input: C; 0900; 1030

Actual captured output:

Vehicle C car/B bike: C
Entry HHMM: 0900
Exit HHMM: 1030
Charged hours: 2
Parking fee: Rs 60

Output image: test_1_output_capture.png

Test 2: Bike overnight

Input: B; 2300; 0030

Actual captured output:

Vehicle C car/B bike: B
Entry HHMM: 2300
Exit HHMM: 0030
Charged hours: 2
Parking fee: Rs 30

Output image: test_2_output_capture.png

## Conclusion

The tested program applies the stated rules and prints the required result.

Output images are rendered from actual captured program transcripts, not native screenshots of a terminal window.
