# Rock Paper Scissors

Simple Rock, Paper, Scissors written in Python with CLI and Tkinter GUI.

## How to run
1. Ensure Python 3 is installed (Tkinter ships with the standard Python build on Windows/macOS).
2. From the project folder run:

   ```bash
   python rock_paper_scissors.py
   ```

   This opens the GUI. To use the CLI loop instead, import the module and call `play_game()` from a Python shell.

## What it does
- Prompts you to choose rock, paper, or scissors, or type `quit` to exit.
- Generates the computer's choice randomly.
- Reports the winner of each round and keeps score until you quit.

## Current status
- Single-player against the computer with a Tkinter GUI.
- Buttons for Rock/Paper/Scissors plus reset and quit.
- Scoreboard for player vs computer.
- CLI loop still available via `play_game()` if imported manually.

## Ideas to expand
- Add best-of-N or timed matches.
- Include ASCII art for each choice.
- Track high scores or win streaks.
- Provide a simple menu and colored output.
