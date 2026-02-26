import random
import time

# creating list of variables
OPERATORS = ["+", "-", "*"]
MIN_OPERAND = 3
MAX_OPERAND = 40
TOTAL_PROBLEMS = 10


# defining a function for generating problem
def generate_problems():
    # generate random numbers
    left = random.randint(MIN_OPERAND, MAX_OPERAND)
    right = random.randint(MIN_OPERAND, MAX_OPERAND)
    operator = random.choice(OPERATORS)
    expr = str(left) + " " + operator + " " + str(right)
    answer = eval(expr)

    return expr, answer


wrong = 0
input("press enter to start!")
print("----------------")
start_time = time.time()

for i in range(TOTAL_PROBLEMS):

    expr, answer = generate_problems()
    while True:
        guess = input("problem #" + str(i+1) + ": " + expr + " = ")
        if guess == str(answer):
            break
        wrong += 1
end_time = time.time()
total_time = end_time - start_time


print("----------------")
print("Nice work! You finished in", total_time, "seconds!")
print("You got " + str(wrong) + " questions incorrect.")
