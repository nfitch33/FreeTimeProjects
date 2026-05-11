import random

# Define ladders and chutes
ladders = {
    1: 38, 4: 14, 9: 31, 21: 42, 28: 84,
    36: 44, 51: 67, 71: 91, 80: 100
}

chutes = {
    16: 6, 47: 26, 49: 11, 56: 53,
    62: 19, 64: 60, 87: 24, 93: 73,
    95: 75, 98: 78
}

def roll_die():
    return random.randint(1, 6)

def move_player(position):
    roll = roll_die()
    print(f"  Rolled a {roll}")
    if position + roll > 100:
        print(f"  Can't move, need exact roll to reach 100.")
        return position
    position += roll

    if position in ladders:
        print(f"  Landed on a LADDER! Climb up from {position} to {ladders[position]}")
        position = ladders[position]
    elif position in chutes:
        print(f"  Oh no, a CHUTE! Slide down from {position} to {chutes[position]}")
        position = chutes[position]
    else:
        print(f"  Moved to {position}")
    return position

def print_board(player_positions, player_names):
    print("\n📦 Current Board:")
    for row in range(10, 0, -1):
        line = []
        for col in range(1, 11):
            num = (row - 1) * 10 + col
            # Make rows snake (right-to-left on even rows)
            if row % 2 == 0:
                num = (row - 1) * 10 + (10 - col + 1)

            # Check if any player is on this square
            players_on_square = [name[0].upper() for i, name in enumerate(player_names) if player_positions[i] == num]
            
            if len(players_on_square) > 1:
                cell = ''.join(players_on_square)[:2]  # Show max 2 players' initials
            elif players_on_square:
                cell = ' ' + players_on_square[0]
            else:
                cell = str(num).rjust(2)

            line.append(cell)
        print(" ".join(line))
    print()  # Extra newline

def get_positive_int(prompt):
    while True:
        try:
            val = int(input(prompt))
            if val > 0:
                return val
            else:
                print("Please enter a positive number.")
        except ValueError:
            print("Invalid input. Please enter a number.")

def play_game():
    print("🎲 Welcome to Chutes and Ladders!")
    num_players = get_positive_int("How many players? ")

    player_names = []
    for i in range(num_players):
        name = input(f"Enter name for Player {i + 1}: ").strip()
        if not name:
            name = f"Player{i + 1}"
        player_names.append(name)

    player_positions = [0] * num_players
    winner = None

    while not winner:
        for i, player in enumerate(player_names):
            input(f"{player}'s turn! Press Enter to roll the die...")
            print(f"{player}:")
            player_positions[i] = move_player(player_positions[i])
            print(f"  {player}'s position: {player_positions[i]}\n")

            if player_positions[i] == 100:
                winner = player
                break
        
        print_board(player_positions, player_names)

    print(f"🏆 {winner} wins! Congratulations! 🎉")

if __name__ == "__main__":
    play_game()
