height = int(input("Enter the height of the triangle: "))
for i in range(height):
    for j in range(i + 1):
        print("*", end="")
    print()