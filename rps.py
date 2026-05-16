import random


user_score = 0
computer_score = 0
game_history = []  
choices = ["rock", "paper", "scissors"]

print("--- Welcome to the Extreme Arena ---")

while True:

    computer_choice = random.choice(choices)
    

    user_input = input("\nRock, Paper, or Scissors? (or 'quit' to exit): ").lower()
    

    if user_input == "quit":
        break
    

    if user_input not in choices:
        print("Invalid choice! Please type 'rock', 'paper', or 'scissors'.")
        continue


    if user_input == computer_choice:
        result = "Draw"
        print(f"Both chose {user_input}. It's a draw!")
    elif (user_input == "rock" and computer_choice == "scissors") or \
         (user_input == "scissors" and computer_choice == "paper") or \
         (user_input == "paper" and computer_choice == "rock"):
        result = "Win"
        user_score += 1
        print(f"You win! {user_input.capitalize()} beats {computer_choice}.")
    else:
        result = "Loss"
        computer_score += 1
        print(f"You lose! {computer_choice.capitalize()} beats {user_input}.")


    game_history.append(f"{result}: {user_input} vs {computer_choice}")


print("\n" + "="*30)
print("FINAL SESSION AUDIT")
print("="*30)


for i, entry in enumerate(game_history, 1):
    print(f"Round {i}: {entry}")


print(f"\nFINAL SCORE -> YOU: {user_score} | COMPUTER: {computer_score}")
print("="*30)