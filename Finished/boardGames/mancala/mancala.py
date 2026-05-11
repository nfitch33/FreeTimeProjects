import copy

class Mancala:
    def __init__(self):
        # 6 pits per side + 1 store per side
        self.board = [4] * 6 + [0] + [4] * 6 + [0]
        self.player_pits = range(0, 6)
        self.ai_pits = range(7, 13)

    def print_board(self):
        print("\n          AI Side")
        print("  ---------------------------")
        print("  |", end=" ")
        for i in range(12, 6, -1):
            print(f"{self.board[i]:2}", end="  ")
        print("|")
        print(f"{self.board[13]:2}                           {self.board[6]:2}")
        print("  |", end=" ")
        for i in range(0, 6):
            print(f"{self.board[i]:2}", end="  ")
        print("|")
        print("  ---------------------------")
        print("    ", end="")
        for i in range(1, 7):
            print(f" {i} ", end=" ")
        print("\n         Your Side \n")

    def is_game_over(self):
        return all(self.board[i] == 0 for i in self.player_pits) or \
               all(self.board[i] == 0 for i in self.ai_pits)

    def collect_remaining_stones(self):
        self.board[6] += sum(self.board[i] for i in self.player_pits)
        self.board[13] += sum(self.board[i] for i in self.ai_pits)
        for i in self.player_pits:
            self.board[i] = 0
        for i in self.ai_pits:
            self.board[i] = 0

    def valid_moves(self, is_player=True):
        side = self.player_pits if is_player else self.ai_pits
        return [i for i in side if self.board[i] > 0]

    def make_move(self, pit_index, is_player=True):
        stones = self.board[pit_index]
        self.board[pit_index] = 0
        index = pit_index

        while stones > 0:
            index = (index + 1) % 14
            if is_player and index == 13:
                continue
            if not is_player and index == 6:
                continue
            self.board[index] += 1
            stones -= 1

        # Capture rule
        if is_player and index in self.player_pits and self.board[index] == 1:
            opposite = 12 - index
            if self.board[opposite] > 0:
                self.board[6] += self.board[opposite] + 1
                self.board[opposite] = 0
                self.board[index] = 0
        elif not is_player and index in self.ai_pits and self.board[index] == 1:
            opposite = 12 - index
            if self.board[opposite] > 0:
                self.board[13] += self.board[opposite] + 1
                self.board[opposite] = 0
                self.board[index] = 0

        # Extra turn if last stone in store
        if is_player and index == 6:
            return True
        if not is_player and index == 13:
            return True
        return False

    def evaluate_board(self):
        return self.board[13] - self.board[6]

    def ai_choose_move(self):
        moves = self.valid_moves(is_player=False)
        best_score = float('-inf')
        best_move = moves[0]

        for move in moves:
            sim = copy.deepcopy(self)
            again = sim.make_move(move, is_player=False)
            score = sim.evaluate_board()
            if again:
                score += 0.5  # Favor extra turns
            if score > best_score:
                best_score = score
                best_move = move

        print(f"AI chooses pit {best_move - 6}")
        return best_move

def main():
    game = Mancala()
    print("Welcome to Mancala!")
    print("You're playing the bottom row (pits 1–6).")
    game.print_board()

    while not game.is_game_over():
        # --- Player's turn ---
        while True:
            valid = game.valid_moves(is_player=True)
            if not valid:
                break
            try:
                move = int(input("Your move (1–6): ")) - 1
                if move not in valid:
                    raise ValueError
            except ValueError:
                print("Invalid input. Pick a pit number with stones (1–6).")
                continue

            again = game.make_move(move, is_player=True)
            game.print_board()
            if not again:
                break

        if game.is_game_over():
            break

        # --- AI's turn ---
        while True:
            valid = game.valid_moves(is_player=False)
            if not valid:
                break
            move = game.ai_choose_move()
            again = game.make_move(move, is_player=False)
            game.print_board()
            if not again:
                break

    # --- Endgame ---
    print("Game Over!")
    game.collect_remaining_stones()
    game.print_board()
    print(f"Your score: {game.board[6]}")
    print(f"AI score:   {game.board[13]}")
    if game.board[6] > game.board[13]:
        print("🎉 You win!")
    elif game.board[6] < game.board[13]:
        print("🤖 AI wins!")
    else:
        print("🤝 It's a tie!")

if __name__ == "__main__":
    main()
