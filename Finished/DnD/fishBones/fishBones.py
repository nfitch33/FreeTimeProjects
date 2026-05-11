import random

def roll_dice():
    return random.randint(1, 6), random.randint(1, 6)

def calculate_score(dice):
    total = sum(dice)
    # Double score if doubles
    if dice[0] == dice[1]:
        total *= 2
    return total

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
    if dice == (1, 1):
        points = 0
    else:
        points = calculate_score(dice)
    return f"{dice[0]}&{dice[1]}({points})"

def print_score_sheet(players, rounds, all_rounds_rolls, scores):
    # Header
    header = "Player     "
    for r in range(1, rounds + 1):
        header += f"R{r:<8}"
    header += "Total"
    print("\n" + header)
    print("-" * (10 + rounds * 9 + 5))

    # Each player's row
    for i, player in enumerate(players):
        row = f"{player:<10}"
        for r in range(rounds):
            dice = all_rounds_rolls[i][r]
            cell = format_round_cell(dice)
            row += f"{cell:<9}"
        row += str(scores[i])
        print(row)

def fishbones_game():
    print("Welcome to Fishbones!")

    num_players = get_positive_int("Enter number of players: ")
    rounds = get_positive_int("Enter number of rounds: ")

    players = []
    scores = [0] * num_players
    all_rounds_rolls = [[(0, 0)] * rounds for _ in range(num_players)]  # to store dice per round per player

    for i in range(num_players):
        name = input(f"Enter name for Player {i + 1}: ").strip()
        if not name:
            name = f"Player{i + 1}"
        players.append(name)

    for round_num in range(rounds):
        print(f"\n--- Round {round_num + 1} ---")

        for i, player in enumerate(players):
            input(f"{player}'s turn! Press Enter to roll dice...")
            dice = roll_dice()
            print(f"Rolled dice: {dice[0]} and {dice[1]}")

            all_rounds_rolls[i][round_num] = dice

            if dice == (1, 1):
                scores[i] = 0
                print(f"Oh no, snake eyes! {player} loses all points!")
            else:
                round_score = calculate_score(dice)
                scores[i] += round_score
                print(f"{player} scores {round_score} points this round. Total: {scores[i]}")

        # Show the score sheet after each round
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
    fishbones_game()
