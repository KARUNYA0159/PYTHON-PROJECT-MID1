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
