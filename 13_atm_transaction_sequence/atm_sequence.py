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
