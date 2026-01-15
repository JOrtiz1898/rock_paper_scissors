import random
import tkinter as tk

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
    # Mapping for shorthand inputs
    choice_map = {'r': 'rock', 'p': 'paper', 's': 'scissors'}
    valid_choices = ['rock', 'paper', 'scissors', 'r', 'p', 's']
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

class RockPaperScissorsGUI:
    """Simple Tkinter GUI for Rock Paper Scissors."""

    def __init__(self, root):
        self.root = root
        self.root.title("Rock Paper Scissors")

        self.player_score = 0
        self.computer_score = 0

        self.status_var = tk.StringVar(value="Choose rock, paper, or scissors.")
        self.score_var = tk.StringVar(value="Player: 0  Computer: 0")
        self.choices_var = tk.StringVar(value="")

        container = tk.Frame(root, padx=16, pady=16)
        container.pack(fill="both", expand=True)

        title = tk.Label(container, text="Rock Paper Scissors", font=("Segoe UI", 16, "bold"))
        title.pack(pady=(0, 12))

        status = tk.Label(container, textvariable=self.status_var, font=("Segoe UI", 11))
        status.pack(pady=(0, 8))

        choices = tk.Label(container, textvariable=self.choices_var, font=("Segoe UI", 10))
        choices.pack(pady=(0, 12))

        buttons_frame = tk.Frame(container)
        buttons_frame.pack(pady=(0, 12))

        for choice in ("rock", "paper", "scissors"):
            btn = tk.Button(
                buttons_frame,
                text=choice.capitalize(),
                width=12,
                command=lambda c=choice: self.handle_choice(c),
            )
            btn.pack(side="left", padx=4)

        score = tk.Label(container, textvariable=self.score_var, font=("Segoe UI", 11, "bold"))
        score.pack(pady=(0, 12))

        actions = tk.Frame(container)
        actions.pack()

        tk.Button(actions, text="Reset", width=10, command=self.reset).pack(side="left", padx=4)
        tk.Button(actions, text="Quit", width=10, command=root.quit).pack(side="left", padx=4)

    def handle_choice(self, player_choice):
        computer_choice = get_computer_choice()
        result = determine_winner(player_choice, computer_choice)

        if result == 'player':
            self.player_score += 1
            status = "You win this round!"
        elif result == 'computer':
            self.computer_score += 1
            status = "Computer wins this round."
        else:
            status = "It's a tie."

        self.choices_var.set(f"You chose {player_choice}. Computer chose {computer_choice}.")
        self.status_var.set(status)
        self.update_scoreboard()

    def update_scoreboard(self):
        self.score_var.set(f"Player: {self.player_score}  Computer: {self.computer_score}")

    def reset(self):
        self.player_score = 0
        self.computer_score = 0
        self.status_var.set("Choose rock, paper, or scissors.")
        self.choices_var.set("")
        self.update_scoreboard()


def launch_gui():
    """Start the Tkinter GUI."""
    root = tk.Tk()
    RockPaperScissorsGUI(root)
    root.mainloop()


if __name__ == "__main__":
    launch_gui()