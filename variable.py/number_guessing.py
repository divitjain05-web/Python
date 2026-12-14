hearts=5
from random import randint
number = randint(1, 50)
guess = None
while guess != number:
    guess = int(input("Guess a number between 1 and 50: "))
    if guess < number or guess > number:
        print("The number is above",number-10,"and below",number+10)
        if guess!= number:
            print("You have lost a heart!Try again!")
            hearts -= 1
            print("You have",hearts,"hearts left.")
            if hearts == 0:
                print("You have lost all your hearts! Game over!")
else : print("Congratulations! You guessed the number!")