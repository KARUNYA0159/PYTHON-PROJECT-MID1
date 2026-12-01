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
