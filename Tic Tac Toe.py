# Tic Tac Toe - Human vs Smart AI (Minimax)

board = ["1","2","3",
         "4","5","6",
         "7","8","9"]

human = "X"
ai = "O"


def print_board():
    print()
    print(board[0], "|", board[1], "|", board[2])
    print("--+---+--")
    print(board[3], "|", board[4], "|", board[5])
    print("--+---+--")
    print(board[6], "|", board[7], "|", board[8])
    print()


def check_winner(b, player):
    win = [
        [0,1,2],[3,4,5],[6,7,8],
        [0,3,6],[1,4,7],[2,5,8],
        [0,4,8],[2,4,6]
    ]
    for w in win:
        if b[w[0]] == b[w[1]] == b[w[2]] == player:
            return True
    return False


def is_draw(b):
    for i in b:
        if i != "X" and i != "O":
            return False
    return True


# MINIMAX ALGORITHM
def minimax(b, is_maximizing):

    if check_winner(b, ai):
        return 1
    if check_winner(b, human):
        return -1
    if is_draw(b):
        return 0

    if is_maximizing:
        best_score = -999
        for i in range(9):
            if b[i] != "X" and b[i] != "O":
                temp = b[i]
                b[i] = ai
                score = minimax(b, False)
                b[i] = temp
                if score > best_score:
                    best_score = score
        return best_score

    else:
        best_score = 999
        for i in range(9):
            if b[i] != "X" and b[i] != "O":
                temp = b[i]
                b[i] = human
                score = minimax(b, True)
                b[i] = temp
                if score < best_score:
                    best_score = score
        return best_score


def best_move():
    best_score = -999
    move = 0

    for i in range(9):
        if board[i] != "X" and board[i] != "O":
            temp = board[i]
            board[i] = ai

            score = minimax(board, False)

            board[i] = temp

            if score > best_score:
                best_score = score
                move = i

    return move


print("TIC TAC TOE - SMART AI (UNBEATABLE)")
print("You are X, AI is O")
print_board()

while True:

    # Human move
    pos = int(input("Your move (1-9): "))

    if board[pos-1] == "X" or board[pos-1] == "O":
        print("Invalid move!")
        continue

    board[pos-1] = human
    print_board()

    if check_winner(board, human):
        print("You Win!")
        break

    if is_draw(board):
        print("Draw!")
        break

    # AI move
    print("AI is thinking...")
    move = best_move()
    board[move] = ai

    print_board()

    if check_winner(board, ai):
        print("AI Wins!")
        break

    if is_draw(board):
        print("Draw!")
        break