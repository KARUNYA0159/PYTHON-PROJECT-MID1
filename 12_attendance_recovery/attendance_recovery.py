held = int(input("Classes held: "))
attended = int(input("Classes attended: "))
print("Current attendance:", round(attended / held * 100, 2), "%")
required = 0
while attended / held * 100 < 75:
    attended = attended + 1
    held = held + 1
    required = required + 1
print("Consecutive classes to attend:", required)
print("Attendance after recovery:", round(attended / held * 100, 2), "%")
