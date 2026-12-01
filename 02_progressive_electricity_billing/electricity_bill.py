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
