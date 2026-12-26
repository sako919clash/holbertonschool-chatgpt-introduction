
#!/usr/bin/python3

def print_board(board):
    for row in board:
        print(" | ".join(row))
        print("-" * 5)


def check_winner(board):
    # Check rows
    for row in board:
        if row[0] == row[1] == row[2] and row[0] != " ":
            return row[0]

    # Check columns
    for col in range(3):
        if board[0][col] == board[1][col] == board[2][col] and board[0][col] != " ":
            return board[0][col]

    # Check diagonals
    if board[0][0] == board[1][1] == board[2][2] and board[0][0] != " ":
        return board[0][0]

    if board[0][2] == board[1][1] == board[2][0] and board[0][2] != " ":
        return board[0][2]

    return None


def tic_tac_toe():
    board = [[" "] * 3 for _ in range(3)]
    player = "X"

    while True:
        print_board(board)

        try:
            row = int(input("Enter row (0, 1, or 2) for player " + player + ": "))
            col = int(input("Enter column (0, 1, or 2) for player " + player + ": "))

        except ValueError:
            print("Invalid input! Please enter numbers only.")
            continue

        # Check coordinates
        if row not in range(3) or col not in range(3):
            print("Invalid position! Enter numbers between 0 and 2.")
            continue

        # Check if position is already occupied
        if board[row][col] != " ":
            print("That spot is already taken! Try again.")
            continue

        # Place player's symbol
        board[row][col] = player

        # Check for winner
        winner = check_winner(board)

        if winner:
            print_board(board)
            print("Player " + winner + " wins!")
            break

        # Check for draw
        if all(cell != " " for row in board for cell in row):
            print_board(board)
            print("It's a draw!")
            break

        # Switch players
        player = "O" if player == "X" else "X"


tic_tac_toe()

