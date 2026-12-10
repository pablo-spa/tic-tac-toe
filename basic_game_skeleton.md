# Tic-Tac-Toe: basic game skeleton

A skeleton is the structure of the program without the inside of the functions.
Fill in each `pass` yourself, one function at a time, and test as you go.

## The idea

The board is a list of 3 rows, and each row is a list of 3 cells:

```python
[[" ", " ", " "],
 [" ", " ", " "],
 [" ", " ", " "]]
```

So `board[1][2]` means row 2, column 3 (lists start at 0).

## One game, step by step

1. Create an empty board.
2. Show the board.
3. Ask the current player for a row and a column.
4. Place their mark (X or O) on the board.
5. If they have 3 in a row, they win. Stop.
6. If the board is full, it's a draw. Stop.
7. Switch to the other player and go back to step 2.

## Skeleton code

```python
# Create an empty 3x3 board
def create_board():
    # Hint: a list with 3 rows, each row has 3 cells with " "
    pass


# Print the board on the screen
def show_board(board):
    # Hint: loop over the rows and print each one, e.g. " | ".join(row)
    pass


# Ask the player for a row and a column until they choose a free spot
def ask_move(board, player):
    # Hint: use input() inside a while True loop
    # Check 1: the answer is 1, 2 or 3
    # Check 2: the cell is empty (" ")
    # Remember: the player types 1-3, but lists start at 0
    # Return: row, col
    pass


# Check if the player has 3 in a row (row, column or diagonal)
def check_winner(board, player):
    # Hint: there are 8 ways to win (3 rows, 3 columns, 2 diagonals)
    # Return: True or False
    pass


# Check if the board is full (no empty cells left)
def is_full(board):
    # Hint: look for " " in each row
    # Return: True or False
    pass


# Return the other player: X becomes O, and O becomes X
def switch_player(player):
    pass


# Play one full game
def play_game():
    # board = create_board()
    # player = "X"
    # while True:
    #     show the board
    #     ask for a move and place the mark
    #     if the player won: print the winner and stop
    #     if the board is full: print "draw" and stop
    #     switch the player
    pass


# Tic-tac-toe game
if __name__ == "__main__":
    print("Welcome to a new round of Tic-Tac-Toe!")
    play_game()
```

## Test each function on its own

```python
board = create_board()
show_board(board)                  # empty board?

board[0] = ["X", "X", "X"]
print(check_winner(board, "X"))    # True
print(check_winner(board, "O"))    # False
print(is_full(board))              # False

print(switch_player("X"))          # O
```
