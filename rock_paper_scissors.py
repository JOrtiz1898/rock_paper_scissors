import random

def get_computer_choice():
    """Randomly return rock, paper, or scissors."""
    return random.choice(['rock', 'paper', 'scissors'])

def determine_winner(player, computer):
    """Determine the winner of a single round."""
    if player == computer:
        return 'tie'
    
    winning_combinations = {
        'rock': 'scissors',
        'paper': 'rock',
        'scissors': 'paper'
    }
    
    if winning_combinations[player] == computer:
        return 'player'
    return 'computer'

def play_game():
    """Main game loop."""
    player_score = 0
    computer_score = 0
    valid_choices = ['rock', 'paper', 'scissors']
    
    print("Welcome to Rock Paper Scissors!")
    print("Type 'quit' to exit.\n")
    
    while True:
        player_input = input("Enter your choice (rock/paper/scissors): ").lower()
        
        if player_input == 'quit':
            print(f"\nFinal Score - Player: {player_score}, Computer: {computer_score}")
            print("Thanks for playing!")
            break
        
        if player_input not in valid_choices:
            print("Invalid choice. Please enter rock, paper, or scissors.\n")
            continue
        
        computer_choice = get_computer_choice()
        result = determine_winner(player_input, computer_choice)
        
        print(f"You chose: {player_input}")
        print(f"Computer chose: {computer_choice}")
        
        if result == 'player':
            print("You win this round!")
            player_score += 1
        elif result == 'computer':
            print("Computer wins this round!")
            computer_score += 1
        else:
            print("It's a tie!")
        
        print(f"Score - Player: {player_score}, Computer: {computer_score}\n")

if __name__ == "__main__":
    play_game()