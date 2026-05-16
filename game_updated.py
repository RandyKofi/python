import random
words = ["Vortex", "Glimmer", "Bicycle", "Thunder", "Canyon", "Pinnacle", "Saffron", "Echo", "Quiver", "Labyrinth", "Melody", "Orchard", "Zephyr", "Horizon", "Velvet", "Summit", "Junction", "Lantern", "Fossil", "Anchor"]
secret_word = random.choice(words)
while True:
    guess = input("Guess the word: ")
    if guess == secret_word:
        print("correct")
        break
    else:
        print("incorrect")