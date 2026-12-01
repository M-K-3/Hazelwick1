frostydays = 0
total_temp = 0
highest_temp = None
days = int(input("How many days?  "))
for i in range(1, days + 1):
    print(f"Day {i}")
    temp = float(input("Enter your temp:  "))
    total_temp += temp
    if highest_temp is None or temp > highest_temp:
        highest_temp = temp
    if temp < 0:
        frostydays += 1

print(f"Average temperature: {total_temp / days}")
print(f"Highest temperature: {highest_temp}")
print(f"Number of frosty days: {frostydays}")