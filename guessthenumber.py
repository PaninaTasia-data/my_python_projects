#A simple game. You need to guess the number. 

import random
secret = random.randint(1,100)
attempt = 0

while True:
    try: 
        guess = int(input("Welcome to my NUMBER GUESSING GAME! Guess the number by 1 to 100. Enter your guess: "))
        attempt += 1
        if guess == secret: 
            print(f"Congratulations! You guessed it in {attempt} attempts!")
            break
        elif guess < secret :
            print("Ohh, it is too low. Try again!")
        else:
            print("Ohh, it is too high. Try again!")

print("Thank you for this game!")
