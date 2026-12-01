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
