# In this script you can write your code.
# Start by writing all the functions.
# In the last part after if __name__ == "__main__": you can call the functions to play your game.
# If you run `uv run python tic_tac_toe.py` in the command line the game will start. Try it out! ;)

# Function for ... (displaying the board?)
#Display the board
# Create an empty 3x3 board (a list of 3 rows, each row has 3 empty cells)
def create_board():
    return [[" ", " ", " "],
            [" ", " ", " "],
            [" ", " ", " "]]


# Print the board on the screen
def show_board(board):
    print()
    for row in board:
        print(" | ".join(row))
        print("-" * 9)


# Ask the player for a row and a column until they choose a free spot
def ask_move(board, player):
    while True:
        row = input(f"Player {player}, choose a row (1-3): ")
        col = input(f"Player {player}, choose a column (1-3): ")

        # Check that the player typed 1, 2 or 3
        if row in ("1", "2", "3") and col in ("1", "2", "3"):
            row = int(row) - 1  # lists start at 0, so we subtract 1
            col = int(col) - 1

            # Check that the spot is empty
            if board[row][col] == " ":
                return row, col
            print("That spot is already taken. Try again.")
        else:
            print("Please type 1, 2 or 3.")


# Check if the player has 3 in a row (row, column or diagonal)
def check_winner(board, player):
    for i in range(3):
        # Row i
        if board[i][0] == board[i][1] == board[i][2] == player:
            return True
        # Column i
        if board[0][i] == board[1][i] == board[2][i] == player:
            return True

    # The two diagonals
    if board[0][0] == board[1][1] == board[2][2] == player:
        return True
    if board[0][2] == board[1][1] == board[2][0] == player:
        return True

    return False


# Check if the board is full (no empty cells left)
def is_full(board):
    for row in board:
        if " " in row:  # found an empty cell, so the board is not full
            return False
    return True


# Return the other player: X becomes O, and O becomes X
def switch_player(player):
    if player == "X":
        return "O"
    return "X"


# Play one full game, from an empty board until a win or a draw
def play_game():
    board = create_board()
    player = "X"  # X always starts

    # Keep playing until someone wins or the board is full
    while True:
        show_board(board)
        row, col = ask_move(board, player)
        board[row][col] = player  # place the mark

        # If this player won, show the board and stop the game
        if check_winner(board, player):
            show_board(board)
            print(f"Player {player} wins!")
            break

        # If the board is full and nobody won, it's a draw
        if is_full(board):
            show_board(board)
            print("It's a draw!")
            break

        # Switch to the other player
        player = switch_player(player)


# Tic-tac-toe game
if __name__ == "__main__":
    print("Welcome to a new round of Tic-Tac-Toe!")

    play_game()