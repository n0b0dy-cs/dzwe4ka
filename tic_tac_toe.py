def print_board(board):
    print()
    for i in range(3):
        print(" " + " | ".join(board[i * 3:(i + 1) * 3]))
        if i < 2:
            print("---+---+---")
    print()

def check_winner(board):
    wins = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),  # строки
        (0, 3, 6), (1, 4, 7), (2, 5, 8),  # столбцы
        (0, 4, 8), (2, 4, 6)              # диагонали
    ]
    for a, b, c in wins:
        if board[a] == board[b] == board[c] and board[a] != " ":
            return board[a]
    return None

def is_draw(board):
    return " " not in board

def main():
    board = [" "] * 9
    current_player = "X"

    print("Крестики-нолики")
    print("Позиции на поле идут так:")
    print(" 1 | 2 | 3")
    print("---+---+---")
    print(" 4 | 5 | 6")
    print("---+---+---")
    print(" 7 | 8 | 9")

    while True:
        print_board(board)

        try:
            move = int(input(f"Игрок {current_player}, выбери позицию (1-9): ")) - 1
            if move < 0 or move > 8:
                print("Нужно ввести число от 1 до 9.")
                continue
            if board[move] != " ":
                print("Эта клетка уже занята.")
                continue
        except ValueError:
            print("Нужно ввести число.")
            continue

        board[move] = current_player

        winner = check_winner(board)
        if winner:
            print_board(board)
            print(f"Победил игрок {winner}!")
            break

        if is_draw(board):
            print_board(board)
            print("Ничья!")
            break

        current_player = "O" if current_player == "X" else "X"

if __name__ == "__main__":
    main()