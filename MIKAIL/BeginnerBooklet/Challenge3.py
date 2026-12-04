total = 0
items =  int(input("How many items do you need:  "))
for i in range(1, items+1):
    price = float(input(f"Price of item {i}:  £"))
    total += price

if total <= 20:
    print(f"Total: £{total}")
else:
    tenpercent = total / 10
    twentypercent = tenpercent * 2
    total -= twentypercent
    print(f"20% discount. Total: £{total}")