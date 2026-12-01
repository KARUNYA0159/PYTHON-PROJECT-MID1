players = [("Asha", [18, 20, 19]),
           ("Ravi", [25, 12, 22]),
           ("Meena", [20, 20, 20])]
totals = []
spreads = []
for player in players:
    name, scores = player
    total = sum(scores)
    spread = max(scores) - min(scores)
    totals.append(total)
    spreads.append(spread)
    print(name, "total:", total, "average:", round(total / 3, 2), "spread:", spread)
best = max(totals)
consistent = min(spreads)
print("Top scorer(s):")
for index in range(3):
    if totals[index] == best:
        print(players[index][0])
print("Most consistent player(s):")
for index in range(3):
    if spreads[index] == consistent:
        print(players[index][0])
