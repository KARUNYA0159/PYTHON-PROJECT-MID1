names = []
lines = []
taxes = []
for item in range(3):
    name = input("Product name: ")
    price = float(input("Unit price: "))
    quantity = int(input("Quantity: "))
    category = input("Category F/G: ").upper()
    line = price * quantity
    if category == "F":
        tax = line * 0.05
    else:
        tax = line * 0.12
    names.append(name)
    lines.append(line)
    taxes.append(tax)
subtotal = sum(lines)
tax_total = sum(taxes)
if subtotal >= 1000:
    discount = subtotal * 0.10
    if discount > 150:
        discount = 150
else:
    discount = 0
print("ITEMIZED BILL")
for index in range(3):
    print(names[index], "Rs", round(lines[index], 2), "tax Rs", round(taxes[index], 2))
print("Subtotal: Rs", round(subtotal, 2))
print("Tax: Rs", round(tax_total, 2))
print("Discount: Rs", round(discount, 2))
print("Amount payable: Rs", round(subtotal + tax_total - discount, 2))
