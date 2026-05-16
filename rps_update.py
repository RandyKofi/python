import random
user_score = 0
computer_score = 0
choices = ("rock", "paper", "scissors")
game_history = []

while True:
    computer_choice = random.choice(choices)

    user_choice = input("\nRock, Paper, or Scissors? (or 'Quit' to exit)").lower()

    if user_choice == "quit":
        break
        

    if user_choice not in choices:
        print("Invalidchoice")
        continue
    if user_choice == computer_choice:
        print("Draw")
        result = "draw"
    elif user_choice == "rock" and computer_choice == "scissors" or\
         user_choice == "scissors" and computer_choice == "paper" or\
         user_choice == "paper" and computer_choice == "rock":
        result = "win"
        user_score += 1
        print(f"You won {user_choice.capitalize()} beats {computer_choice.capitalize()}")

    else:
        result = "loss"
        computer_score += 1
        print(f"You lost {computer_choice.capitalize()} beats {user_choice.capitalize()}")

    game_history.append(f"{result}: {user_choice} vs {computer_choice} ")

print("\n" + "="*30)
print("FINAL SCORE")
print("="*30)

for i, entry in enumerate(game_history, 1):
    print(f"round {i}: {entry}")

print(f"\nFINACL SCORE: YOU:{user_score} VS COMPUTER: {computer_score}")
print("\n" + "="*30)
