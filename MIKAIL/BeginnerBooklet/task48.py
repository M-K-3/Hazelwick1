for row in range(1, 4):
	line = ""
	for column in range(1, 4):
		if column > 1:
			line += " "
		line += f"({row},{column})"
	print(line)