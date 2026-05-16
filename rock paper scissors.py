import random
user_score = 0
computer_score = 0 
choices = ["rock", "paper", "scissors"]
while True:
    computer_choice = random.choice(choices)
    user_choice = input("Rock, paper, Scissors? shoot! ").lower()
    if user_choice == computer_choice:
        print("draw")
        would_you_like_to_play_again = input("would you like to play again? (yes/no) ").lower()
        if would_you_like_to_play_again == "no":
            break
        else:
            continue
    elif user_choice == "rock" and computer_choice == "scissors" or \
         user_choice == "scissors" and computer_choice == "paper" or \
         user_choice == "paper" and computer_choice == "rock":
        print("you win!")
        user_score += 1    
    else:
        print("you lose!")
        computer_score += 1 

        play_again = input("would you like to play again? (yes/no) ").lower()
        if play_again == "no":
            break
        else:
            continue
            
        
    
print(f"your score: {user_score}")
print(f"computer score: {computer_score}")