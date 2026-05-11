import random

SIZE = 10
SHIPS = [5, 4, 3, 3, 2, 2]

def create_board():
    return [['~'] * SIZE for _ in range(SIZE)]

def print_board(board, hide_ships=True):
    print("  " + " ".join(str(i) for i in range(SIZE)))
    for idx, row in enumerate(board):
        display_row = []
        for cell in row:
            if hide_ships and cell == 'S':
                display_row.append('~')
            else:
                display_row.append(cell)
        print(f"{idx} " + " ".join(display_row))

def can_place_ship(board, row, col, length, orientation):
    def neighbors_clear(r, c):
        for dr in [-1, 0, 1]:
            for dc in [-1, 0, 1]:
                nr, nc = r + dr, c + dc
                if 0 <= nr < SIZE and 0 <= nc < SIZE:
                    if board[nr][nc] == 'S':
                        return False
        return True

    if orientation == 'H':
        if col + length > SIZE:
            return False
        for i in range(length):
            if board[row][col + i] != '~' or not neighbors_clear(row, col + i):
                return False
        return True
    else:
        if row + length > SIZE:
            return False
        for i in range(length):
            if board[row + i][col] != '~' or not neighbors_clear(row + i, col):
                return False
        return True

def place_ship(board, length):
    while True:
        orientation = random.choice(['H', 'V'])
        if orientation == 'H':
            row = random.randint(0, SIZE - 1)
            col = random.randint(0, SIZE - length)
        else:
            row = random.randint(0, SIZE - length)
            col = random.randint(0, SIZE - 1)
        if can_place_ship(board, row, col, length, orientation):
            if orientation == 'H':
                for i in range(length):
                    board[row][col + i] = 'S'
            else:
                for i in range(length):
                    board[row + i][col] = 'S'
            return

def player_place_ships(board):
    print("Place your ships on the board.")
    print("\nCurrent board:")
    print_board(board, hide_ships=False)

    for length in SHIPS:
        print(f"\nPlace ship of length {length}")
        while True:
            inp = input(f"Enter starting row, col and orientation (H or V) for ship length {length} (e.g. 2 3 H): ").upper().split()
            if len(inp) != 3:
                print("Invalid input format.")
                continue
            try:
                row, col = int(inp[0]), int(inp[1])
                orientation = inp[2]
                if orientation not in ['H', 'V']:
                    print("Orientation must be H or V.")
                    continue
                if not (0 <= row < SIZE and 0 <= col < SIZE):
                    print("Coordinates out of range.")
                    continue
                if not can_place_ship(board, row, col, length, orientation):
                    print("Cannot place ship there. It either goes out of bounds, overlaps, or is adjacent to another ship.")
                    continue
                if orientation == 'H':
                    for i in range(length):
                        board[row][col + i] = 'S'
                else:
                    for i in range(length):
                        board[row + i][col] = 'S'
                print("\nCurrent board after placing the ship:")
                print_board(board, hide_ships=False)
                break
            except ValueError:
                print("Invalid coordinates.")
    print("All ships placed!")

def check_all_sunk(board):
    return not any('S' in row for row in board)

def get_adjacent_cells(r, c):
    directions = [(-1,0),(1,0),(0,-1),(0,1)]
    return [(r+dr, c+dc) for dr, dc in directions if 0 <= r+dr < SIZE and 0 <= c+dc < SIZE]

def find_sunk_ship_length(board, r, c):
    visited = set()
    stack = [(r, c)]

    while stack:
        cr, cc = stack.pop()
        visited.add((cr, cc))
        for nr, nc in get_adjacent_cells(cr, cc):
            if (nr, nc) not in visited and board[nr][nc] == 'X':
                stack.append((nr, nc))
    return len(visited)

def take_shot(board, shots_board, row, col):
    if shots_board[row][col] != '~':
        print("Already shot there!")
        return False, False, 0
    if board[row][col] == 'S':
        print("Hit!")
        shots_board[row][col] = 'X'
        board[row][col] = 'X'
        sunk = not any('S' in row for row in board)
        if sunk:
            length = find_sunk_ship_length(board, row, col)
            return True, True, length
        return True, False, 0
    else:
        print("Miss.")
        shots_board[row][col] = 'O'
        board[row][col] = 'O'
        return False, False, 0

def ai_take_shot(player_board, ai_shots, target_queue, last_hit_cells):
    def get_orientation(cells):
        if len(cells) < 2:
            return None
        (r1, c1), (r2, c2) = cells[0], cells[1]
        if r1 == r2:
            return 'H'
        elif c1 == c2:
            return 'V'
        return None

    def get_line_targets(cells, orientation):
        cells = sorted(cells)
        targets = []
        if orientation == 'H':
            r = cells[0][0]
            c_start = cells[0][1] - 1
            c_end = cells[-1][1] + 1
            if 0 <= c_start < SIZE and ai_shots[r][c_start] == '~':
                targets.append((r, c_start))
            if 0 <= c_end < SIZE and ai_shots[r][c_end] == '~':
                targets.append((r, c_end))
        elif orientation == 'V':
            c = cells[0][1]
            r_start = cells[0][0] - 1
            r_end = cells[-1][0] + 1
            if 0 <= r_start < SIZE and ai_shots[r_start][c] == '~':
                targets.append((r_start, c))
            if 0 <= r_end < SIZE and ai_shots[r_end][c] == '~':
                targets.append((r_end, c))
        return targets

    # Target known locations first
    while target_queue:
        r, c = target_queue.pop(0)
        if ai_shots[r][c] == '~':
            break
    else:
        # Random shot
        while True:
            r, c = random.randint(0, SIZE - 1), random.randint(0, SIZE - 1)
            if ai_shots[r][c] == '~':
                break

    hit, sunk, length = take_shot(player_board, ai_shots, r, c)
    print(f"AI shoots at {r}, {c}.")

    if hit:
        last_hit_cells.append((r, c))
        if not sunk:
            orientation = get_orientation(last_hit_cells)
            if orientation:
                new_targets = get_line_targets(last_hit_cells, orientation)
            else:
                new_targets = get_adjacent_cells(r, c)
            for t in new_targets:
                if t not in target_queue and ai_shots[t[0]][t[1]] == '~':
                    target_queue.append(t)
        else:
            print(f"AI sunk your ship of length {length}!")
            last_hit_cells.clear()
            target_queue.clear()

    return hit, sunk, target_queue, last_hit_cells, (r, c)

def main():
    player_board = create_board()
    ai_board = create_board()
    player_shots = create_board()
    ai_shots = create_board()

    # Player places ships
    player_place_ships(player_board)

    # AI places ships
    for length in SHIPS:
        place_ship(ai_board, length)

    print("\nGame start! Your board:")
    print_board(player_board, hide_ships=False)

    target_queue = []
    last_hit_cells = []

    while True:
        print("\nYour shots board:")
        print_board(player_shots)

        # Player's turn
        while True:
            try:
                shot = input("Enter row and col to shoot (e.g. 3 4): ").split()
                if len(shot) != 2:
                    print("Invalid input.")
                    continue
                r, c = int(shot[0]), int(shot[1])
                if not (0 <= r < SIZE and 0 <= c < SIZE):
                    print("Coordinates out of range.")
                    continue
                hit, sunk, length = take_shot(ai_board, player_shots, r, c)
                if sunk:
                    print(f"You sunk a ship of length {length}!")
                break
            except ValueError:
                print("Invalid input.")

        if check_all_sunk(ai_board):
            print("Congratulations! You sank all AI ships and won!")
            break

        # AI's turn
        print("\nAI's turn:")
        hit, sunk, target_queue, last_hit_cells, (r, c) = ai_take_shot(player_board, ai_shots, target_queue, last_hit_cells)
        print(f"AI shoots at {r}, {c}.")

        if sunk:
            print("AI sunk one of your ships!")

        if check_all_sunk(player_board):
            print("AI sank all your ships! You lose!")
            break

        print("\nYour board:")
        print_board(player_board, hide_ships=False)


# Entry point
if __name__ == "__main__":
    main()
