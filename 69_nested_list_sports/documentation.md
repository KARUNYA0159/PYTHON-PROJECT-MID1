# Case Study 69: Nested List Sports Performance Analysis

Assignment item 69 | Concepts: nested lists, tuples, unpacking, loops, arithmetic, conditionals

## Problem statement

Compare three players using three match scores each, calculating totals, averages, and consistency by score spread.

## Objectives

Store player tuples with nested score lists; calculate metrics; identify top scorer and smallest spread.

## Assumptions

Non-negative scores. Lower spread means more consistent. Ties are all reported.

## Algorithm

For each (name, scores) tuple calculate sum, average and max-min spread. Store values. Loop again to print tied leaders.

## Flowchart (text form)

START -> player tuple list -> unpack each -> compute total average spread -> find tied leaders -> report -> END

## Pseudocode

FOR each (name, scores): total=sum; spread=max-min; append metrics
Find max total and min spread
PRINT every player matching each leader value

## Python source code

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

## Test cases

Test 1: Embedded match results

Input: (no input; use built-in player data)

Actual captured output:

Asha total: 57 average: 19.0 spread: 2
Ravi total: 59 average: 19.67 spread: 13
Meena total: 60 average: 20.0 spread: 0
Top scorer(s):
Meena
Most consistent player(s):
Meena

Output image: test_1_output_capture.png

Test 2: Tie case

Input: (set Asha and Meena scores to [20, 20, 20])

Actual captured output:

Asha total: 60 average: 20.0 spread: 0
Ravi total: 59 average: 19.67 spread: 13
Meena total: 60 average: 20.0 spread: 0
Top scorer(s):
Asha
Meena
Most consistent player(s):
Asha
Meena

Output image: test_2_output_capture.png

## Conclusion

The tested program applies the stated rules and prints the required result.

Output images are rendered from actual captured program transcripts, not native screenshots of a terminal window.
