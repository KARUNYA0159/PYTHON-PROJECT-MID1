# Case Study 7: Retail Billing with Multiple Discount Rules

Assignment item 7 | Concepts: variables, strings, arithmetic, conditionals, loops, lists

## Problem statement

Create an itemized three-product invoice with category tax and a threshold basket discount subject to a maximum concession.

## Objectives

Calculate line totals and category tax; apply a subtotal threshold and discount cap; print final payable amount.

## Assumptions

Exactly three items. Category F has 5% tax and G has 12%. Subtotal of at least Rs 1000 earns 10% discount capped at Rs 150. Positive prices and quantities.

## Algorithm

Read three product records. Calculate line amount and tax by category. Total subtotal and tax. Apply discount threshold and cap. Print invoice lines and grand total.

## Flowchart (text form)

START -> read product, price, qty, category x3 -> calculate line/tax -> subtotal and tax -> discount threshold/cap -> print invoice -> END

## Pseudocode

REPEAT 3 times: read name, price, quantity, category
line = price * quantity; tax = line * category rate
subtotal = sum(lines); total_tax = sum(taxes)
IF subtotal >= 1000: discount = MIN(subtotal*0.10, 150) ELSE 0
PRINT final = subtotal + tax - discount

## Python source code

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

## Test cases

Test 1: Below threshold

Input: Tea; 100; 2; F; Soap; 100; 1; G; Rice; 400; 1; F

Actual captured output:

Product name: Tea
Unit price: 100
Quantity: 2
Category F/G: F
Product name: Soap
Unit price: 100
Quantity: 1
Category F/G: G
Product name: Rice
Unit price: 400
Quantity: 1
Category F/G: F
ITEMIZED BILL
Tea Rs 200.0 tax Rs 10.0
Soap Rs 100.0 tax Rs 12.0
Rice Rs 400.0 tax Rs 20.0
Subtotal: Rs 700.0
Tax: Rs 42.0
Discount: Rs 0
Amount payable: Rs 742.0

Output image: test_1_output_capture.png

Test 2: Discount cap

Input: Bag; 1000; 1; G; Shoes; 1000; 1; G; Book; 500; 1; F

Actual captured output:

Product name: Bag
Unit price: 1000
Quantity: 1
Category F/G: G
Product name: Shoes
Unit price: 1000
Quantity: 1
Category F/G: G
Product name: Book
Unit price: 500
Quantity: 1
Category F/G: F
ITEMIZED BILL
Bag Rs 1000.0 tax Rs 120.0
Shoes Rs 1000.0 tax Rs 120.0
Book Rs 500.0 tax Rs 25.0
Subtotal: Rs 2500.0
Tax: Rs 265.0
Discount: Rs 150
Amount payable: Rs 2615.0

Output image: test_2_output_capture.png

## Conclusion

The tested program applies the stated rules and prints the required result.

Output images are rendered from actual captured program transcripts, not native screenshots of a terminal window.
