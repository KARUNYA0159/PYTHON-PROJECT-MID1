# Case Study 13: ATM Transaction Sequence Simulation

Assignment item 13 | Concepts: variables, numeric types, conditionals, for loop, transaction sequence

## Problem statement

Process four deposits and withdrawals while enforcing available balance and a per-withdrawal limit.

## Objectives

Update running balance; accept valid operations; reject invalid withdrawals; summarize results.

## Assumptions

Starting balance Rs 1000. Four operations. Withdrawal maximum Rs 500 and cannot exceed current balance. D=deposit, W=withdrawal.

## Algorithm

Repeat four times, read transaction type and amount. Accept positive deposits. Accept withdrawals only if within both limits. Otherwise reject. Print counts and balance.

## Flowchart (text form)

START -> balance 1000 -> read 4 operations -> deposit? add : check withdrawal constraints -> accept/reject -> summary -> END

## Pseudocode

FOR 4 transactions: read type and amount
IF valid deposit: balance += amount
ELSE IF withdrawal <= 500 AND <= balance: balance -= amount
ELSE: rejected += 1
PRINT final balance, accepted, rejected

## Python source code

balance = 1000
accepted = 0
rejected = 0
for number in range(4):
    kind = input("Type D/W: ").upper()
    amount = float(input("Amount: "))
    if kind == "D" and amount > 0:
        balance = balance + amount
        accepted = accepted + 1
        print("Deposit accepted.")
    elif kind == "W" and amount > 0 and amount <= 500 and amount <= balance:
        balance = balance - amount
        accepted = accepted + 1
        print("Withdrawal accepted.")
    else:
        rejected = rejected + 1
        print("Transaction rejected.")
print("Final balance: Rs", round(balance, 2))
print("Accepted:", accepted, "Rejected:", rejected)

## Test cases

Test 1: Accepted sequence

Input: D; 500; W; 300; W; 400; D; 100

Actual captured output:

Type D/W: D
Amount: 500
Deposit accepted.
Type D/W: W
Amount: 300
Withdrawal accepted.
Type D/W: W
Amount: 400
Withdrawal accepted.
Type D/W: D
Amount: 100
Deposit accepted.
Final balance: Rs 900.0
Accepted: 4 Rejected: 0

Output image: test_1_output_capture.png

Test 2: Rejected withdrawals

Input: W; 600; W; 1000; D; 200; W; 500

Actual captured output:

Type D/W: W
Amount: 600
Transaction rejected.
Type D/W: W
Amount: 1000
Transaction rejected.
Type D/W: D
Amount: 200
Deposit accepted.
Type D/W: W
Amount: 500
Withdrawal accepted.
Final balance: Rs 700.0
Accepted: 2 Rejected: 2

Output image: test_2_output_capture.png

## Conclusion

The tested program applies the stated rules and prints the required result.

Output images are rendered from actual captured program transcripts, not native screenshots of a terminal window.
