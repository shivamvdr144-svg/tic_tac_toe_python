


board = [" "] * 9
wins = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),  # rows
    (0, 3, 6), (1, 4, 7), (2, 5, 8),  # columns
    (0, 4, 8), (2, 4, 6),             # diagonals
]
def show():
    for r in range(0,9,3):
        print(" " + " | ".join(board[r:r+3]))
        if r < 6:
            print("---+---+---")
def winner():
        for a,b,c in wins:
            if board[a] == board[b] == board[c] != " ":
                return board[a]
        return None
player = "X"
for turn in range(9):
    show()
    while True:
        move = input(f"Player {player}, choose 1-9: ")
        if move.isdigit() and 1 <= int(move) <= 9 and board[int(move)-1] == " ":
            board[int(move)-1] = player
            break
        print("Invalid or taken. Try again.")
    if winner():
        show()
        print(f"Player {player} wins!")
        break
    player = "O" if player == "X" else "X" 
else:
    show()
    print("It's a draw!")
     