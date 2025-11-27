import random
import os

def init_board(n):
    board = []
    for i in range(n):
        row = []
        for j in range(n):
            row.append(' ')
        board.append(row)
    return board

def show(board):
    n = len(board)
    print()
    for i in range(n):
        line = ""
        for j in range(n):
            line += board[i][j]
            if j < n - 1:
                line += " | "
        print(line)
        if i < n - 1:
            print("-" * (4 * n - 3))

def valid_move(board, r, c):
    n = len(board)
    if r < 0 or r >= n or c < 0 or c >= n:
        return False
    if board[r][c] != ' ':
        return False
    return True

def check_win(board, player):
    n = len(board)
    for i in range(n):
        win_row = True
        win_col = True
        for j in range(n):
            if board[i][j] != player:
                win_row = False
            if board[j][i] != player:
                win_col = False
        if win_row or win_col:
            return True
    diag1 = True
    diag2 = True
    for i in range(n):
        if board[i][i] != player:
            diag1 = False
        if board[i][n-1-i] != player:
            diag2 = False
    return diag1 or diag2

def full(board):
    for row in board:
        for cell in row:
            if cell == ' ':
                return False
    return True

def get_size():
    while True:
        try:
            n = int(input("Напишите размеры поля (n x n, n >= 1): "))
            if n < 1:
                print("Размер должен быть больше 0")
                continue
            return n
        except ValueError:
            print("Нужно ввести целое число")

def get_move(n, player):
    while True:
        try:
            s = input(f"Игрок {player}, введи строку и столбец через пробел, от 0 до {n-1}): ")
            parts = s.split()
            if len(parts) != 2:
                print("Нужно два числа!")
                continue
            r = int(parts[0])
            c = int(parts[1])
            return r, c
        except ValueError:
            print("Ошибка: введите два числа")

def save_stats(winner, n):
    folder = "stats"
    if not os.path.exists(folder):
        os.makedirs(folder)
    path = os.path.join(folder, "games.txt")
    with open(path, "a", encoding="utf-8") as f:
        if winner == "draw":
            f.write(f"Поле: {n}x{n}, результат: Ничья\n")
        else:
            f.write(f"Поле: {n}x{n}, победил: {winner}\n")

def play():
    print("\n Крестики-Нолики ")
    n = get_size()
    board = init_board(n)

    first = random.choice(['X', 'O'])
    print(f"Первый ходит: {first}")
    cur = first

    while True:
        show(board)
        r, c = get_move(n, cur)
        if not valid_move(board, r, c):
            print("Неправильный ход — клетка использована или неверно написаны координаты поля")
            continue

        board[r][c] = cur

        if check_win(board, cur):
            show(board)
            print(f" Игрок {cur} победил")
            save_stats(cur, n)
            break

        if full(board):
            show(board)
            print("Ничья")
            save_stats("draw", n)
            break

        cur = 'O' if cur == 'X' else 'X'

def main():
    print("Игра 'Крестики-Нолики'!")

    while True:
        play()
        print()
        again = input("Хочешь сыграть ещё? (да/нет): ").strip().lower()
        if again not in ['да']:
            print("Хорошая игра")
            break

if __name__ == "__main__":
    main()