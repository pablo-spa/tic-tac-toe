# Advanced version of Tic-Tac-Toe.
# It reuses the basic game and adds extra features on top:
#   - cells numbered 1-9 (you type just one number)
#   - colors (X is red, O is blue)
#   - the winning line is highlighted
#   - undo your last move with 'u'
#   - play against a friend or against the computer (easy, medium or unbeatable)
#   - player names and a score board across rounds
#   - clear screen between turns
#   - the starting player alternates each round
#   - type 'q' at any time to quit
#
# Run it from this folder with: uv run python tic_tac_toe_advanced.py

import random
import time

# Reuse these functions from the basic game (tic_tac_toe.py)
from tic_tac_toe import create_board, is_full, switch_player


# ---------- Colors ----------
# These are special codes that the terminal turns into colors.
RESET = "\033[0m"       # go back to the normal color
RED = "\033[31m"
BLUE = "\033[34m"
GREEN = "\033[1;32m"    # bold green, used for the winning line
GRAY = "\033[90m"       # used for the cell numbers


# The symbol shown on the screen for each player.
# Inside the code the players are still "X" and "O", only the display changes.
# You can change "●" to any symbol you like, for example "■" or "@".
SYMBOLS = {"X": "X", "O": "●"}


# Return the player's symbol wrapped in its color
def color_mark(mark):
    if mark == "X":
        return f"{RED}{SYMBOLS['X']}{RESET}"
    return f"{BLUE}{SYMBOLS['O']}{RESET}"


# ---------- Winning lines ----------

# All 8 ways to win: 3 rows, 3 columns and 2 diagonals, as (row, col) cells
LINES = [
    [(0, 0), (0, 1), (0, 2)],
    [(1, 0), (1, 1), (1, 2)],
    [(2, 0), (2, 1), (2, 2)],
    [(0, 0), (1, 0), (2, 0)],
    [(0, 1), (1, 1), (2, 1)],
    [(0, 2), (1, 2), (2, 2)],
    [(0, 0), (1, 1), (2, 2)],
    [(0, 2), (1, 1), (2, 0)],
]


# If this mark has 3 in a row, return those 3 cells. Otherwise return None.
def find_winning_line(board, mark):
    for line in LINES:
        if all(board[row][col] == mark for row, col in line):
            return line
    return None


# Return a list of all the empty cells as (row, col)
def empty_cells(board):
    return [(r, c) for r in range(3) for c in range(3) if board[r][c] == " "]


# ---------- Screen helpers ----------

# Clear the terminal so only the current board is visible
def clear_screen():
    print("\033[H\033[J", end="")


# Print the board with colors. Empty cells show their number (1-9) as a hint.
# Cells in winning_line are highlighted in green.
def show_board(board, winning_line=None):
    print()
    for row in range(3):
        cells = []
        for col in range(3):
            if winning_line and (row, col) in winning_line:
                text = f"{GREEN}{SYMBOLS[board[row][col]]}{RESET}"  # winning line
            elif board[row][col] == " ":
                text = f"{GRAY}{row * 3 + col + 1}{RESET}"       # empty: show its number
            else:
                text = color_mark(board[row][col])               # X or O
            cells.append(text)
        print("|".join(f" {cell} " for cell in cells))
        if row < 2:
            print("---+---+---")
    print()


# Print the score of every player and the number of draws
def show_scores(names, scores):
    print(f"Score -> {names['X']} ({color_mark('X')}): {scores['X']} | "
          f"{names['O']} ({color_mark('O')}): {scores['O']} | Draws: {scores['draws']}")


# Clear the screen and show everything the players need to see
def show_screen(names, scores, board, message, winning_line=None):
    clear_screen()
    show_scores(names, scores)
    show_board(board, winning_line)
    if message:
        print(message)


# ---------- Questions ----------

# Ask if we play against the computer (returns True) or a friend (False)
def ask_game_mode():
    while True:
        answer = input("1 player (vs computer) or 2 players? Type 1 or 2: ").strip()
        if answer == "1":
            return True
        if answer == "2":
            return False
        print("Please type 1 or 2.")


# Ask how strong the computer should be: "easy", "medium" or "hard"
def ask_difficulty():
    levels = {"1": "easy", "2": "medium", "3": "hard"}
    while True:
        answer = input("Difficulty: 1 = easy, 2 = medium, 3 = hard (unbeatable): ").strip()
        if answer in levels:
            return levels[answer]
        print("Please type 1, 2 or 3.")


# Ask for the player names (the computer gets its own name)
def ask_names(vs_computer):
    name_x = input(f"Name of player {color_mark('X')}: ").strip() or "Player 1"
    if vs_computer:
        name_o = "Computer"
    else:
        name_o = input(f"Name of player {color_mark('O')}: ").strip() or "Player 2"
    return {"X": name_x, "O": name_o}


# Ask if the players want another round (returns True for yes, False for no)
def play_again():
    while True:
        answer = input("Play again? (y/n): ").strip().lower()
        if answer == "y":
            return True
        if answer == "n":
            return False
        print("Please type y or n.")


# ---------- Moves ----------

# Ask a human for a move. Returns (row, col), or "undo", or "quit".
def ask_human_move(board, name, mark):
    while True:
        answer = input(f"{name} ({color_mark(mark)}), choose a cell (1-9), "
                       f"'u' to undo, 'q' to quit: ")
        answer = answer.strip().lower()

        if answer == "q":
            return "quit"
        if answer == "u":
            return "undo"

        if answer.isdigit() and 1 <= int(answer) <= 9:
            number = int(answer) - 1
            row = number // 3  # cells 1-3 are row 0, 4-6 row 1, 7-9 row 2
            col = number % 3   # the position inside the row
            if board[row][col] == " ":
                return row, col
            print("That cell is already taken. Try again.")
        else:
            print("Please type a number from 1 to 9, 'u' or 'q'.")


# Take back the last move. Returns (who plays next, message to show).
# history is a list of the moves so far: (row, col, mark)
def undo_move(board, history, vs_computer, player):
    if vs_computer:
        # Against the computer we undo 2 moves (the computer's and yours),
        # so it's your turn again. The human always plays X.
        if not any(mark == "X" for row, col, mark in history):
            return player, "Nothing to undo yet."
        while True:
            row, col, mark = history.pop()
            board[row][col] = " "
            if mark == "X":
                return mark, "Move undone."

    # Two players: undo just the last move, and that player goes again
    if not history:
        return player, "Nothing to undo yet."
    row, col, mark = history.pop()
    board[row][col] = " "
    return mark, "Move undone."


# ---------- The unbeatable computer ----------

# Minimax: imagine every possible way the game could continue and give a score.
#    +1 = the computer wins, -1 = the computer loses, 0 = draw.
# 'player' is whose turn it is in the imagined game.
def minimax(board, player, computer):
    # The game is over? Return the score.
    if find_winning_line(board, computer):
        return 1
    if find_winning_line(board, switch_player(computer)):
        return -1
    if is_full(board):
        return 0

    # Otherwise try every empty cell and collect the scores
    results = []
    for row, col in empty_cells(board):
        board[row][col] = player                                   # try the move
        results.append(minimax(board, switch_player(player), computer))
        board[row][col] = " "                                      # undo it

    # The computer picks the best score for itself, the opponent picks the worst for it
    if player == computer:
        return max(results)
    return min(results)


# HARD: the computer tries each empty cell and picks the one with the best minimax score
def hard_move(board, mark):
    cells = empty_cells(board)

    # On an empty board every corner is equally good, and it saves time
    if len(cells) == 9:
        return random.choice([(0, 0), (0, 2), (2, 0), (2, 2)])

    best_score = -2
    best_moves = []
    for row, col in cells:
        board[row][col] = mark
        score = minimax(board, switch_player(mark), mark)
        board[row][col] = " "

        if score > best_score:
            best_score = score
            best_moves = [(row, col)]
        elif score == best_score:
            best_moves.append((row, col))

    return random.choice(best_moves)  # pick randomly between equally good moves


# EASY: the computer picks any empty cell at random
def easy_move(board, mark):
    return random.choice(empty_cells(board))


# Look for a cell where this mark would win right now. Returns (row, col) or None.
def find_winning_move(board, mark):
    for row, col in empty_cells(board):
        board[row][col] = mark                       # try the move...
        wins = find_winning_line(board, mark) is not None
        board[row][col] = " "                        # ...and undo it
        if wins:
            return row, col
    return None


# MEDIUM: win if it can, block your win if it must, otherwise pick randomly.
# It only looks one move ahead, so you can beat it with a trap.
def medium_move(board, mark):
    move = find_winning_move(board, mark)                    # 1. win
    if move is None:
        move = find_winning_move(board, switch_player(mark))  # 2. block
    if move is None:
        move = random.choice(empty_cells(board))             # 3. random
    return move


# Pick the computer's move using the chosen difficulty
def computer_move(board, mark, difficulty):
    if difficulty == "easy":
        return easy_move(board, mark)
    if difficulty == "medium":
        return medium_move(board, mark)
    return hard_move(board, mark)


# ---------- One round ----------

# Play one round. Returns False if someone quit, True otherwise.
def play_round(names, scores, first_player, vs_computer, difficulty):
    board = create_board()
    player = first_player
    message = ""
    history = []  # every move so far, so we can undo

    while True:
        show_screen(names, scores, board, message)
        message = ""

        if vs_computer and player == "O":
            # Computer's turn
            print("Computer is thinking...")
            time.sleep(0.7)
            row, col = computer_move(board, player, difficulty)
            message = f"Computer chose cell {row * 3 + col + 1}."
        else:
            # Human's turn
            move = ask_human_move(board, names[player], player)
            if move == "quit":
                return False
            if move == "undo":
                player, message = undo_move(board, history, vs_computer, player)
                continue  # show the board again
            row, col = move

        board[row][col] = player            # place the mark
        history.append((row, col, player))  # remember it for undo

        # Did this player win?
        line = find_winning_line(board, player)
        if line:
            scores[player] += 1
            show_screen(names, scores, board, "", line)
            print(f"{names[player]} ({color_mark(player)}) wins!")
            return True

        # Is the board full with no winner?
        if is_full(board):
            scores["draws"] += 1
            show_screen(names, scores, board, "")
            print("It's a draw!")
            return True

        player = switch_player(player)


# ---------- Advanced game ----------
if __name__ == "__main__":
    print("Welcome to Tic-Tac-Toe (advanced version)!")

    vs_computer = ask_game_mode()
    difficulty = None  # only used when playing against the computer
    if vs_computer:
        difficulty = ask_difficulty()
    names = ask_names(vs_computer)
    scores = {"X": 0, "O": 0, "draws": 0}
    first_player = "X"

    # Play rounds until someone quits or the players don't want another one
    while True:
        finished = play_round(names, scores, first_player, vs_computer, difficulty)
        if not finished or not play_again():
            break
        first_player = switch_player(first_player)  # the other player starts next

    print()
    show_scores(names, scores)
    print("Thanks for playing!")
