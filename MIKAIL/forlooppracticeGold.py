target_total = int(input("Target total (2 to 12): "))
while target_total < 2 or target_total > 12:
    target_total = int(input("Please enter a total from 2 to 12: "))

ways = 0
for die_one in range(1, 7):
    for die_two in range(1, 7):
        if die_one + die_two == target_total:
            print(f"{die_one} + {die_two} = {target_total}")
            ways += 1

print(f"There are {ways} ways to roll {target_total}.")
print(f"Chance: {ways} out of 36.")