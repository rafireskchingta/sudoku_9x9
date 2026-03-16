import time

PUZZLE = [
    [0, 0, 0, 2, 6, 0, 7, 0, 1],
    [6, 8, 0, 0, 7, 0, 0, 9, 0],
    [1, 9, 0, 0, 0, 4, 5, 0, 0],
    [8, 2, 0, 1, 0, 0, 0, 4, 0],
    [0, 0, 4, 6, 0, 2, 9, 0, 0],
    [0, 5, 0, 0, 0, 3, 0, 2, 8],
    [0, 0, 9, 3, 0, 0, 0, 7, 4],
    [0, 4, 0, 0, 5, 0, 0, 3, 6],
    [7, 0, 3, 0, 1, 8, 0, 0, 0],
]

step_count      = 0
backtrack_count = 0
DELAY           = 0.3


def print_board(board):
    print("  ┌───────┬───────┬───────┐")
    for r in range(9):
        row = "  │"
        for c in range(9):
            val = board[r][c]
            ch  = str(val) if val != 0 else "."
            row += f" {ch}"
            if c in (2, 5):
                row += " │"
        row += " │"
        print(row)
        if r in (2, 5):
            print("  ├───────┼───────┼───────┤")
    print("  └───────┴───────┴───────┘")


def is_valid(board, row, col, num):
    # Cek baris
    if num in board[row]:
        return False
    # Cek kolom
    if num in [board[r][col] for r in range(9)]:
        return False
    # Cek kotak 3x3
    box_r = (row // 3) * 3
    box_c = (col // 3) * 3
    for r in range(box_r, box_r + 3):
        for c in range(box_c, box_c + 3):
            if board[r][c] == num:
                return False
    return True


def find_empty(board):
    for r in range(9):
        for c in range(9):
            if board[r][c] == 0:
                return (r, c)
    return None


def solve(board):
    global step_count, backtrack_count

    pos = find_empty(board)
    if pos is None:
        return True

    row, col = pos

    for num in range(1, 10):
        print(f"Mencoba menaruh angka {num} di baris {row+1}, kolom {col+1}")
        time.sleep(DELAY)

        if is_valid(board, row, col, num):
            board[row][col] = num
            step_count += 1
            print_board(board)
            print()
            time.sleep(DELAY)

            if solve(board):
                return True

            board[row][col] = 0
            backtrack_count += 1
            print(f"Backtracking... (angka {num} di baris {row+1}, kolom {col+1} tidak berhasil)")
            print_board(board)
            print()
            time.sleep(DELAY)

        else:
            print(f"  -> tidak valid, skip")
            time.sleep(DELAY * 0.2)

    return False


def main():
    global step_count, backtrack_count

    board = [row[:] for row in PUZZLE]

    print("=" * 35)
    print("   SUDOKU 9x9 - BACKTRACKING")
    print("=" * 35)
    print()
    print("Puzzle awal:")
    print_board(board)
    print()

    step_count      = 0
    backtrack_count = 0
    start           = time.time()

    result  = solve(board)
    elapsed = time.time() - start

    print("=" * 35)
    if result:
        print("SOLUSI DITEMUKAN!")
        print_board(board)
        print()
        print(f"Langkah   : {step_count}")
        print(f"Backtrack : {backtrack_count}")
        print(f"Waktu     : {elapsed:.2f}s")
    else:
        print("Tidak ada solusi.")
    print("=" * 35)


if __name__ == "__main__":
    main()