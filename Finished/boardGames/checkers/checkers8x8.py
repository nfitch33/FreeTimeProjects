import copy

# Constants
ROWS, COLS = 8, 8
EMPTY = '.'
RED = 'r'  # Human pieces
RED_KING = 'R'
BLACK = 'b'  # AI pieces
BLACK_KING = 'B'

def create_board():
    board = [[EMPTY for _ in range(COLS)] for _ in range(ROWS)]
    for row in range(3):
        for col in range(COLS):
            if (row + col) % 2 == 1:
                board[row][col] = BLACK
    for row in range(5, 8):
        for col in range(COLS):
            if (row + col) % 2 == 1:
                board[row][col] = RED
    return board

def print_board(board):
    print("  " + " ".join(str(i) for i in range(COLS)))
    for i, row in enumerate(board):
        print(str(i) + " " + " ".join(row))
    print()

def opponent(piece):
    if piece.lower() == RED:
        return [BLACK, BLACK_KING]
    else:
        return [RED, RED_KING]

def is_king(piece):
    return piece in (RED_KING, BLACK_KING)

def promote_if_needed(board, row, col):
    piece = board[row][col]
    if piece == RED and row == 0:
        board[row][col] = RED_KING
    elif piece == BLACK and row == ROWS - 1:
        board[row][col] = BLACK_KING

def get_piece_moves(board, row, col):
    moves = []
    piece = board[row][col]
    directions = []

    if piece.lower() == RED:
        directions = [(-1, -1), (-1, 1)]
    if piece.lower() == BLACK:
        directions = [(1, -1), (1, 1)]
    if is_king(piece):
        directions = [(-1, -1), (-1, 1), (1, -1), (1, 1)]

    # Normal moves
    for dr, dc in directions:
        r, c = row + dr, col + dc
        if 0 <= r < ROWS and 0 <= c < COLS and board[r][c] == EMPTY:
            moves.append(((row, col), (r, c)))

    # Jump moves (captures)
    for dr, dc in directions:
        r1, c1 = row + dr, col + dc
        r2, c2 = row + 2*dr, col + 2*dc
        if 0 <= r2 < ROWS and 0 <= c2 < COLS:
            if board[r1][c1] in opponent(piece) and board[r2][c2] == EMPTY:
                moves.append(((row, col), (r2, c2)))

    return moves

def get_all_moves(board, player):
    moves = []
    for r in range(ROWS):
        for c in range(COLS):
            if board[r][c].lower() == player:
                piece_moves = get_piece_moves(board, r, c)
                moves.extend(piece_moves)
    # If any jump moves available, only allow jumps (captures)
    jump_moves = [m for m in moves if abs(m[0][0] - m[1][0]) == 2]
    if jump_moves:
        return jump_moves
    return moves

def make_move(board, move):
    new_board = copy.deepcopy(board)
    start, end = move
    sr, sc = start
    er, ec = end
    piece = new_board[sr][sc]
    new_board[sr][sc] = EMPTY
    new_board[er][ec] = piece

    # If jump, remove the captured piece
    if abs(sr - er) == 2:
        cap_r, cap_c = (sr + er)//2, (sc + ec)//2
        new_board[cap_r][cap_c] = EMPTY

    promote_if_needed(new_board, er, ec)
    return new_board

def game_over(board):
    red_moves = get_all_moves(board, RED)
    black_moves = get_all_moves(board, BLACK)
    red_pieces = any(board[r][c].lower() == RED for r in range(ROWS) for c in range(COLS))
    black_pieces = any(board[r][c].lower() == BLACK for r in range(ROWS) for c in range(COLS))
    if not red_pieces or not red_moves:
        return True, BLACK
    if not black_pieces or not black_moves:
        return True, RED
    return False, None

def evaluate_board(board):
    # Simple evaluation: count pieces and kings
    score = 0
    for r in range(ROWS):
        for c in range(COLS):
            piece = board[r][c]
            if piece == RED:
                score += 1
            elif piece == RED_KING:
                score += 2
            elif piece == BLACK:
                score -= 1
            elif piece == BLACK_KING:
                score -= 2
    return score

def minimax(board, depth, maximizing_player, alpha, beta):
    over, winner = game_over(board)
    if depth == 0 or over:
        return evaluate_board(board), None

    if maximizing_player:
        max_eval = float('-inf')
        best_move = None
        for move in get_all_moves(board, BLACK):
            new_board = make_move(board, move)
            eval_score, _ = minimax(new_board, depth - 1, False, alpha, beta)
            if eval_score > max_eval:
                max_eval = eval_score
                best_move = move
            alpha = max(alpha, eval_score)
            if beta <= alpha:
                break
        return max_eval, best_move
    else:
        min_eval = float('inf')
        best_move = None
        for move in get_all_moves(board, RED):
            new_board = make_move(board, move)
            eval_score, _ = minimax(new_board, depth - 1, True, alpha, beta)
            if eval_score < min_eval:
                min_eval = eval_score
                best_move = move
            beta = min(beta, eval_score)
            if beta <= alpha:
                break
        return min_eval, best_move

def human_turn(board):
    moves = get_all_moves(board, RED)
    if not moves:
        return board, False
    print("Your possible moves (format: start_row start_col end_row end_col):")
    for i, move in enumerate(moves):
        (sr, sc), (er, ec) = move
        print(f"{i}: {sr} {sc} -> {er} {ec}")
    while True:
        try:
            choice = int(input(f"Enter move number (0-{len(moves)-1}): "))
            if 0 <= choice < len(moves):
                break
            else:
                print("Invalid choice.")
        except ValueError:
            print("Enter a number.")
    return make_move(board, moves[choice]), True

def ai_turn(board):
    print("AI is thinking...")
    _, move = minimax(board, 4, True, float('-inf'), float('inf'))
    if move is None:
        return board, False
    print(f"AI moves: {move[0]} -> {move[1]}")
    return make_move(board, move), True

def main():
    board = create_board()
    turn = RED  # Human starts
    while True:
        print_board(board)
        over, winner = game_over(board)
        if over:
            if winner == RED:
                print("You win!")
            else:
                print("AI wins!")
            break

        if turn == RED:
            board, moved = human_turn(board)
            if not moved:
                print("No moves left. AI wins!")
                break
            turn = BLACK
        else:
            board, moved = ai_turn(board)
            if not moved:
                print("No moves left. You win!")
                break
            turn = RED

if __name__ == "__main__":
    main()
