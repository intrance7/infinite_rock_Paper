import random

def get_computer_choice():
    return random.choice(['rock', 'paper', 'scissors'])

def get_winner(user, computer):
    if user == computer:
        return "It's a tie!"
    elif (user == 'rock' and computer == 'scissors') or \
         (user == 'paper' and computer == 'rock') or \
         (user == 'scissors' and computer == 'paper'):
        return f"You win!"
    else:
        return "Computer wins!"

def play():
    user_choice = input("Choose rock, paper, or scissors: ").lower()
    if user_choice not in ['rock', 'paper', 'scissors']:
        print("Invalid choice. Please try again.")
        return

    computer_choice = get_computer_choice()
    print(f"Computer chose: {computer_choice}")
    result = get_winner(user_choice, computer_choice)
    print(result)

if __name__ == "__main__":
    play()
