import random


def ask_question(number):
	operation = random.choice(("+", "-", "*", "/"))
	left, right = random.randint(1, 12), random.randint(1, 12)

	if operation == "/":
		left = right * random.randint(1, 12)

	if operation == "+":
		answer = left + right
	elif operation == "-":
		answer = left - right
	elif operation == "*":
		answer = left * right
	else:
		answer = left // right

	while True:
		try:
			guess = int(input(f"Question {number}: {left} {operation} {right} = "))
			break
		except ValueError:
			print("Please enter a whole number.")

	if guess == answer:
		print("Correct!")
		return 1

	print(f"Incorrect. The answer is {answer}.")
	return 0


def main():
	print("Math Challenge: answer 20 questions to earn a score out of 20!\n")
	score = sum(ask_question(number) for number in range(1, 21))
	print(f"\nFinal score: {score}/20")


main()
