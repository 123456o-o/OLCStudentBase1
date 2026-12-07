
#random number guesser

import random
number = random.randint(1, 100)
correct = 0
tries = 1
testing = input("Are you testing? ")

if testing == "Yes":
    print(number)

for i in range(7):
    while True:
        guess = input("What is your guess? ")

        if not guess.isdigit():
            print("Guess must be a valid number")
        elif int(guess) < 1 or int(guess) > 100:
            print("Guess must be between 1 and 100")
        else:
            print("Number accepted")
            break


    if int(guess) == number:
        print("You guessed correctly!")
        correct = 1
        break
    elif int(guess) > number:
        print(f"{guess} is too big")
        tries = tries + 1
    else:
        print(f"{guess} is too small")
        tries = tries + 1

# if correct == 0:
#     print("-------")
#     print(f"You ran out of guesses, the answer was {number}")
# else:
#     print("-------")
#     print(f"You got it in {tries} tries")

else:
    print(f"You have run out of guesses... the answer is {number}") #for else


