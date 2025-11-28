def print_board(board):
    # prints the board
    print("\n")
    for i in range(3):
        row = ""
        for j in range(3):
            val = board[i][j]
            if val == "":
                row += "   "
            else:
                row += f" {val} "
            if j < 2:
                row += "|"
        print(row)
        if i < 2:
            print("---+---+---")
    print("\n")

def create_board():
    # create a 3x3 board with empty spaces
    return [["" for _ in range(3)] for _ in range(3)]

def get_move(player, board):
    # gets player's move (row, col), assumes player is "X" or "O"
    while True:
        try:
            inp = input(f"Player {player}, enter your move (row and column from 1-3, separated by space): ")
            row, col = map(int, inp.strip().split())
            row -= 1
            col -= 1
            if row not in range(3) or col not in range(3):
                print("Row and column must be 1, 2, or 3. Try again.")
                continue
            if board[row][col] != "":
                print("That spot is already taken. Try again.")
                continue
            return row, col
        except (ValueError, IndexError):
            print("Invalid input. Enter row and column numbers like '1 2'.")

def make_move(board, row, col, player):
    board[row][col] = player

def check_winner(board, player):
    # check rows and columns
    for i in range(3):
        if all(board[i][j] == player for j in range(3)):
            return True
        if all(board[j][i] == player for j in range(3)):
            return True
    # check diagonals
    if all(board[i][i] == player for i in range(3)):
        return True
    if all(board[i][2-i] == player for i in range(3)):
        return True
    return False

def is_board_full(board):
    return all(board[i][j] != "" for i in range(3) for j in range(3))

def play_game():
    board = create_board()
    current_player = "X"
    print_board(board)
    while True:
        row, col = get_move(current_player, board)
        make_move(board, row, col, current_player)
        print_board(board)
        if check_winner(board, current_player):
            print(f"Player {current_player} wins!")
            break
        if is_board_full(board):
            print("It's a draw!")
            break
        current_player = "O" if current_player == "X" else "X"

if __name__ == "__main__":
    print("Welcome to Tic-Tac-Toe!")
    play_game()
