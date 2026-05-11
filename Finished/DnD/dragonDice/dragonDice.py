import random

def roll_dice(num=3):
    return tuple(random.randint(1, 6) for _ in range(num))

def calculate_score(dice):
    return sum(dice)

def get_positive_int(prompt):
    while True:
        try:
            value = int(input(prompt))
            if value > 0:
                return value
            else:
                print("Please enter a positive integer.")
        except ValueError:
            print("Invalid input. Please enter a positive integer.")

def format_round_cell(dice):
    # Format dice rolls like "4&2&6(12)"
    dice_str = '&'.join(str(d) for d in dice)
    points = calculate_score(dice)
    return f"{dice_str}({points})"

def print_score_sheet(players, rounds, all_rounds_rolls, scores):
    header = "Player     "
    for r in range(1, rounds + 1):
        header += f"R{r:<11}"
    header += "Total"
    print("\n" + header)
    print("-" * (10 + rounds * 12 + 5))

    for i, player in enumerate(players):
        row = f"{player:<10}"
        for r in range(rounds):
            dice = all_rounds_rolls[i][r]
            cell = format_round_cell(dice)
            row += f"{cell:<12}"
        row += str(scores[i])
        print(row)

def dragons_dice_game():
    print("Welcome to Dragon’s Dice!")

    num_players = get_positive_int("Enter number of players: ")
    rounds = get_positive_int("Enter number of rounds: ")

    players = []
    scores = [0] * num_players
    all_rounds_rolls = [[(0, 0, 0)] * rounds for _ in range(num_players)]

    for i in range(num_players):
        name = input(f"Enter name for Player {i + 1}: ").strip()
        if not name:
            name = f"Player{i + 1}"
        players.append(name)

    for round_num in range(rounds):
        print(f"\n--- Round {round_num + 1} ---")

        for i, player in enumerate(players):
            input(f"{player}'s turn! Press Enter to roll dice...")
            dice = roll_dice(3)
            print(f"Rolled dice: {dice[0]}, {dice[1]}, {dice[2]}")

            all_rounds_rolls[i][round_num] = dice

            round_score = calculate_score(dice)
            scores[i] += round_score
            print(f"{player} scores {round_score} points this round. Total: {scores[i]}")

        print_score_sheet(players, rounds, all_rounds_rolls, scores)

    print("\n--- Game Over ---")
    print("Final Scores:")
    for player, score in zip(players, scores):
        print(f"{player}: {score}")

    max_score = max(scores)
    winners = [players[i] for i, score in enumerate(scores) if score == max_score]

    if len(winners) > 1:
        print(f"\nIt's a tie between {' and '.join(winners)} with {max_score} points!")
    else:
        print(f"\nCongratulations {winners[0]}! You win with {max_score} points!")

if __name__ == "__main__":
    dragons_dice_game()
