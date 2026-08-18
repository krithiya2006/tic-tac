import random

def play_match(target_score=3):
    user_score = 0
    computer_score = 0
    choices = ["rock", "paper", "scissors"]
    
    
    key_map = {
        "r": "rock", "rock": "rock",
        "p": "paper", "paper": "paper",
        "s": "scissors", "scissors": "scissors"
    }
    
    print(f"\n--- First to {target_score} wins! ---")
    
    while user_score < target_score and computer_score < target_score:
       
        user_input = input("Your choice (r/p/s or rock/paper/scissors): ").strip().lower()
        
        if user_input not in key_map:
            print("Invalid choice! Choose 'r', 'p', or 's'.\n")
            continue
            
        user_choice = key_map[user_input]

        
        computer_choice = random.choice(choices)
        print(f"Computer chose: {computer_choice}")
        
        if user_choice == computer_choice:
            print("It's a tie!")
        elif (
            (user_choice == "rock" and computer_choice == "scissors") or
            (user_choice == "paper" and computer_choice == "rock") or
            (user_choice == "scissors" and computer_choice == "paper")
        ):
            print(f"You win this round! {user_choice.capitalize()} beats {computer_choice}.")
            user_score += 1
        else:
            print(f"Computer wins this round! {computer_choice.capitalize()} beats {user_choice}.")
            computer_score += 1
            
        print(f"Current Score — You: {user_score} | Computer: {computer_score}\n")
    
    print("*" * 35)
    if user_score == target_score:
        print(f" CONGRATULATIONS! You won the game {user_score} to {computer_score}!")
    else:
        print(f" GAME OVER! Computer won the game {computer_score} to {user_score}.")
    print("*" * 35)

def main():
    while True:
        play_match(target_score=3)
        
        again = input("\nDo you want to play again? (yes/no): ").strip().lower()
        if again not in ["yes", "y"]:
            print("\nThanks for playing! See you again!!!")
            break

if __name__ == "__main__":
    main()
