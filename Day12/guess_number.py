# Guess a number between 1 and 100.

# Need random to get the number
import random

# create the number
answer = random.randint(1, 100)

if input("Do you want to play an easy or a hard game? Type 'e' or 'h': ") == 'e':
    loop_count = 10
else:
    loop_count = 5

while loop_count > 0:
    print (f"You have {loop_count} guesses left.")
    guess = int(input("Enter a number between 1 and 100: "))

    if guess == answer:
        print(f"You guessed {guess}. That's right. Congratulations!!")
        loop_count = -1
    elif guess > answer:
        print(f"You guessed {guess}. That's too high.")
        loop_count -= 1
    else:
        print(f"You guessed {guess}. That's too low.")
        loop_count -=1
    if loop_count == 0:
        print (f"The number was {answer}. Sorry You Lose!!!")
