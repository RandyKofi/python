import random

secret = random.randint(1, 10)
while True:
    guess = int(input("Take a guess: "))
    if guess == secret:
        print("Correct!")
        break
    elif guess < secret:
        print("try higher")
    else:
        print("try lower")