def create_board():
    """Create an empty 3x3 game board."""
    return [" "] * 9


def display_board(board):
    """Display the board with column letters and row numbers."""
    print("\n     A   B   C")
    print("   +---+---+---+")

    for row in range(3):
        start = row * 3

        print(
            f" {row + 1} | {board[start]} | "
            f"{board[start + 1]} | {board[start + 2]} |"
        )

        print("   +---+---+---+")

    print()


def get_player_move(board, player):
    """Ask the player for a valid cell reference."""
    while True:
        move = input(
            f"Player {player}, choose a square (A1-C3): "
        ).strip().upper()

        if len(move) != 2:
            print("Invalid input. Use a cell reference like A1 or B2.")
            continue

        column = move[0]
        row = move[1]

        if column not in "ABC" or row not in "123":
            print("Invalid square. Columns are A-C and rows are 1-3.")
            continue

        column_index = "ABC".index(column)
        row_index = int(row) - 1

        position = row_index * 3 + column_index

        if board[position] != " ":
            print("That square is already occupied. Try again.")
            continue

        return position


def make_move(board, position, player):
    """Place the player's symbol on the board."""
    board[position] = player


def check_winner(board, player):
    """Check whether the player has three symbols in a row."""
    winning_combinations = [
        (0, 1, 2),
        (3, 4, 5),
        (6, 7, 8),
        (0, 3, 6),
        (1, 4, 7),
        (2, 5, 8),
        (0, 4, 8),
        (2, 4, 6)
    ]

    return any(
        all(board[position] == player for position in combination)
        for combination in winning_combinations
    )


def check_draw(board):
    """Check whether all squares are occupied."""
    return " " not in board


def switch_player(player):
    """Switch between X and O."""
    return "O" if player == "X" else "X"


def play_game():
    """Run the Tic-Tac-Toe game."""
    board = create_board()
    current_player = "X"

    print("Welcome to Tic-Tac-Toe!")
    print("Player X goes first.")
    print("Enter a column letter and row number, such as B2.")

    while True:
        display_board(board)

        position = get_player_move(board, current_player)
        make_move(board, position, current_player)

        if check_winner(board, current_player):
            display_board(board)
            print(f"Congratulations! Player {current_player} wins!")
            break

        if check_draw(board):
            display_board(board)
            print("It's a draw! Nobody wins.")
            break

        current_player = switch_player(current_player)


if __name__ == "__main__":
    play_game()