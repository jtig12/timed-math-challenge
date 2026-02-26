# TIMED MATH CHALLENGE

### DESCRIPTION

    what this projec is all about is to randomly generate a bunch of different maths questions ask the users those qiestions and then not let them continue until they are correct. We will then time how long it takes them to answer all of the questions.

### Steps taken to develop the project

---

1. First step is to import random numbers and time.
   ```py
       import random
       import time
   ```
2. The next step is to create the list of all the variables the user will need for this project.

   ```py
       OPERATORS = ["+", "-", "*"]
       MIN_OPERAND = 3
       MAX_OPERAND = 40
       TOTAL_PROBLEMS = 10
   ```

3. The next step is to define a function to generate a mathematcal problems.

   ```py
       def generate_problems():
           left = random.randint(MIN_OPERAND,MAX_OPERAND)
           right = random.randint(MIN_OPERAND, MAX_OPERAND)
           operator = random.choice(OPERATORS)
           expr = str(left) + " " + operator + " " + str(right)
           answer = eval(expr)

           return expr, answer
   ```

4. The next step is creating the interface in which the user will interact with.
   ```py
       wrong = 0
       input("press enter to start!")
       print("----------------")
       start_time = time.time()
   ```
5. Next step is to use a loop to keep generating the mathematical problem which the user will solve till they get all of them right and it will display how long it took to do the problem and how many wrong answers.

   ```py
       for i in range(TOTAL_PROBLEMS):

           expr, answer = generate_problems()
           while True:
               guess = input("problem #" + str(i+1) + ": " + expr + " = ")
               if guess == str(answer):
                   break
               wrong += 1
       end_time = time.time()
       total_time = end_time - start_time
   ```

6. Final step is to display the final results to the user.
   ```py
       print("----------------")
       print("Nice work! You finished in", total_time, "seconds!")
       print("You got " + str(wrong) + " questions incorrect.")
   ```

## OUTCOME EXECUTION

![alt text](<Project image 2.png>)
