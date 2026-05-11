# working game, but can see everyones dice rolls

import random

def roll_dice(num):
    return [random.randint(1,6) for _ in range(num)]

def valid_bid(bid, last_bid):
    # bid and last_bid are tuples (quantity, face)
    if last_bid is None:
        return True
    bid_qty, bid_face = bid
    last_qty, last_face = last_bid
    return (bid_qty > last_qty) or (bid_qty == last_qty and bid_face > last_face)

def count_dice(players_dice, face):
    # Count total number of dice showing face across all players
    return sum(d.count(face) for d in players_dice)

def get_bid(player_name, last_bid):
    while True:
        bid_input = input(f"{player_name}, enter your bid as 'quantity face' (e.g. '3 4'): ").strip()
        parts = bid_input.split()
        if len(parts) != 2:
            print("Invalid format. Try again.")
            continue
        try:
            qty = int(parts[0])
            face = int(parts[1])
            if qty < 1 or face < 1 or face > 6:
                print("Quantity must be >= 1 and face between 1 and 6.")
                continue
            if not valid_bid((qty, face), last_bid):
                print(f"Bid must be higher than the previous bid {last_bid[0]} x {last_bid[1]}")
                continue
            return (qty, face)
        except ValueError:
            print("Invalid numbers. Try again.")

def get_challenge(player_name):
    while True:
        response = input(f"{player_name}, do you want to challenge the previous bid? (y/n): ").strip().lower()
        if response in ('y', 'n'):
            return response == 'y'
        print("Please enter 'y' or 'n'.")

def print_player_dice(player_name, dice):
    print(f"{player_name}'s dice: {' '.join(str(d) for d in dice)}")

def liars_dice():
    print("Welcome to Liar's Dice!")

    num_players = 0
    while num_players < 2:
        try:
            num_players = int(input("Enter number of players (minimum 2): "))
            if num_players < 2:
                print("At least two players are required.")
        except ValueError:
            print("Please enter a number.")

    players = []
    for i in range(num_players):
        name = input(f"Enter name for Player {i+1}: ").strip()
        if not name:
            name = f"Player{i+1}"
        players.append(name)

    dice_counts = [5] * num_players
    players_dice = [[] for _ in range(num_players)]
    current_player = 0
    last_bid = None

    while sum(d > 0 for d in dice_counts) > 1:
        print("\n--- New Round ---")
        # Roll dice for all players
        for i in range(num_players):
            if dice_counts[i] > 0:
                players_dice[i] = roll_dice(dice_counts[i])
            else:
                players_dice[i] = []

        # Show dice only to each player (in console, just print, you trust players)
        for i, name in enumerate(players):
            if dice_counts[i] > 0:
                print_player_dice(name, players_dice[i])

        last_bid = None
        round_over = False

        while not round_over:
            player_name = players[current_player]
            if dice_counts[current_player] == 0:
                # Skip eliminated players
                current_player = (current_player + 1) % num_players
                continue

            print(f"\n{player_name}'s turn.")
            if last_bid is None:
                # Must make a bid
                bid = get_bid(player_name, None)
                last_bid = bid
                print(f"{player_name} bids {bid[0]} x {bid[1]}")
            else:
                # Player can challenge or bid
                challenge = get_challenge(player_name)
                if challenge:
                    # Reveal all dice and count
                    qty, face = last_bid
                    total = count_dice(players_dice, face)
                    print(f"\nRevealing all dice:")
                    for i, name in enumerate(players):
                        print_player_dice(name, players_dice[i])

                    print(f"Total dice showing {face}: {total}")
                    if total >= qty:
                        # Bid was correct, challenger loses a die
                        print(f"Bid was correct! {player_name} loses a die.")
                        dice_counts[current_player] -= 1
                    else:
                        # Bid was incorrect, previous bidder loses a die
                        prev_player = (current_player - 1) % num_players
                        print(f"Bid was incorrect! {players[prev_player]} loses a die.")
                        dice_counts[prev_player] -= 1

                    round_over = True
                    break
                else:
                    # Make a new bid
                    bid = get_bid(player_name, last_bid)
                    last_bid = bid
                    print(f"{player_name} bids {bid[0]} x {bid[1]}")

            current_player = (current_player + 1) % num_players

        # Remove players with no dice left
        for i, count in enumerate(dice_counts):
            if count < 0:
                dice_counts[i] = 0

        active_players = [p for i, p in enumerate(players) if dice_counts[i] > 0]

        if len(active_players) == 1:
            print(f"\n🏆 {active_players[0]} wins the game! Congratulations! 🎉")
            break

        print("\nCurrent dice counts:")
        for i, name in enumerate(players):
            print(f"{name}: {dice_counts[i]} dice")

if __name__ == "__main__":
    liars_dice()
