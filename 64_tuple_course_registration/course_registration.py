registrations = [(101, "CS101", "MA101"),
                 (102, "CS101", "CS102"),
                 (101, "PH101", "MA101")]
seen = []
for registration in registrations:
    roll, first, second = registration
    print("Roll", roll, "courses:", first, second)
    duplicate = roll in seen
    if duplicate:
        print("Error: duplicate roll number.")
    else:
        seen.append(roll)
    if first == "CS101" and second == "CS102":
        print("Error: CS101 and CS102 cannot be combined.")
    elif not duplicate:
        print("Registration valid.")
