# Tic Tac Toe
 
A two-player Tic Tac Toe game that runs in the terminal, written in Python.
 
## Features
 
- Two players (X and O) take turns on the same keyboard
- Input validation for invalid numbers and already-taken squares
- Detects wins (rows, columns, diagonals) and draws
 
## Tech Stack
 
- **Language:** Python 3.6+
- **Libraries:** none (standard library only)
- **Interface:** command line (terminal)
- **Editor used:** VS Code
 
## Run
 
```bash
python tictaetoe_me.py
```
 
## How to Play
 
Squares are numbered 1-9, left to right, top to bottom:
 
```
 1 | 2 | 3
---+---+---
 4 | 5 | 6
---+---+---
 7 | 8 | 9
```
 
1. X goes first. Type a number from 1 to 9 and press Enter.
2. Players alternate turns.
3. First to get 3 in a row, column, or diagonal wins.
4. If all 9 squares fill up with no winner, it's a draw.
 
## How It Works
 
- `board`: list of 9 cells (`" "`, `"X"`, or `"O"`)
- `wins`: the 8 winning index combinations
- `show()`: prints the board as a 3x3 grid
- `winner()`: returns the winning symbol, or `None`
- Main loop: runs at most 9 turns; its `else` clause handles the draw
 
## Future Improvements
 
- Single-player mode against the computer
- Play-again option and score tracking
 
