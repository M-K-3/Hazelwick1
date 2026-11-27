row = 1
while row <= 3:
	column = 1
	line = ""
	while column <= 3:
		if column > 1:
			line += " "
		line += f"({row},{column})"
		column += 1
	print(line)
	row += 1