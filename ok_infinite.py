import random

def get_computer_choice():
    return random.choice(['rock', 'paper', 'scissors'])

def get_winner(user, computer):
    if user == computer:
        return "It's a tie!"
    elif (user == 'rock' and computer == 'scissors') or \
         (user == 'paper' and computer == 'rock') or \
         (user == 'scissors' and computer == 'paper'):
        return "You win!"
    else:
        return "Computer wins!"

def play():
    user_choice = input("Choose rock, paper, scissors or 'quit' to stop: ").lower()
    if user_choice == 'quit':
        return False  # Signal to stop the game
    if user_choice not in ['rock', 'paper', 'scissors']:
        print("Invalid choice. Please try again.")
        return True  # Continue the game

    computer_choice = get_computer_choice()
    print(f"Computer chose: {computer_choice}")
    result = get_winner(user_choice, computer_choice)
    print(result)
    return True  # Continue the game

if __name__ == "__main__":
    while True:
        if not play():
            print("Thanks for playing!")
            break
