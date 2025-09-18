import math

# player = X
# AI = O


# making a board
board = [" " for _ in range(9)]

def print_board():
    print()
    for i in range(3):
        row = board[i*3:(i+1)*3]
        print(" | ".join(row))
        if i < 2:
            print("--+---+--")
    print()

def is_winner(brd, player):
    win_conditions = [
        [0,1,2], [3,4,5], [6,7,8],  # rows
        [0,3,6], [1,4,7], [2,5,8],  # columns
        [0,4,8], [2,4,6]            # diagonals
    ]
    return any(all(brd[i] == player for i in combo) for combo in win_conditions)

def is_draw(brd):
    return " " not in brd and not is_winner(brd, "X") and not is_winner(brd, "O")

def get_available_moves(brd):
    return [i for i in range(9) if brd[i] == " "]

def minimax(brd, depth, is_maximizing, alpha, beta):
    if is_winner(brd, "O"):
        return 1
    if is_winner(brd, "X"):
        return -1
    if is_draw(brd):
        return 0

    if is_maximizing:
        max_eval = -math.inf1
        for move in get_available_moves(brd):
            brd[move] = "O"
            eval = minimax(brd, depth + 1, False, alpha, beta)
            brd[move] = " "
            max_eval = max(max_eval, eval)
            alpha = max(alpha, eval)
            if beta <= alpha:
                break
        return max_eval
    else:
        min_eval = math.inf
        for move in get_available_moves(brd):
            brd[move] = "X"
            eval = minimax(brd, depth + 1, True, alpha, beta)
            brd[move] = " "
            min_eval = min(min_eval, eval)
            beta = min(beta, eval)
            if beta <= alpha:
                break
        return min_eval

def ai_move():
    best_score = -math.inf
    move = None
    for i in get_available_moves(board):
        board[i] = "O"
        score = minimax(board, 0, False, -math.inf, math.inf)
        board[i] = " "
        if score > best_score:
            best_score = score
            move = i
    board[move] = "O"

def player_move():
    while True:
        try:
            move = int(input("Enter your move (1-9): ")) - 1
            if board[move] == " ":
                board[move] = "X"
                break
            else:
                print("Cell is already occupied. Try again.")
        except (ValueError, IndexError):
            print("Invalid input. Enter a number from 1 to 9.")

def main():
    print("Welcome to Tic-Tac-Toe!")
    print("You are X. AI is O.")
    print_board()

    while True:
        player_move()
        print_board()
        if is_winner(board, "X"):
            print("🎉 You win!")
            break
        if is_draw(board):
            print("🤝 It's a draw!")
            break

        print("AI's turn...")
        ai_move()
        print_board()
        if is_winner(board, "O"):
            print("💻 AI wins!")
            break
        if is_draw(board):
            print("🤝 It's a draw!")
            break

if __name__ == "__main__":
    main()
