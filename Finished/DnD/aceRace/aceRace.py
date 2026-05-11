import random
from collections import deque

# Suits and track setup
suits = ['♠', '♥', '♦', '♣']
ace_positions = {suit: 0 for suit in suits}
track_length = 6
track_cards = []

# Create and shuffle the deck (remove the Aces)
deck = [f"{rank}{suit}" for suit in suits for rank in
        ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K']]

# Add 2 jokers
deck += ["JOKER", "JOKER"]

random.shuffle(deck)

# Pull 6 face-down cards for the track
for _ in range(track_length):
    track_cards.append(deck.pop())

# Remaining deck for drawing
draw_pile = deque(deck)
flipped = [False] * track_length
log = []
winner = None


def display_board():
    print("\n" + "=" * 40)
    print("🎲 ACE RACE BOARD")
    print("=" * 40)

    # Print track from top (6) to start (0)
    for pos in reversed(range(track_length + 2)):  # 0 to 6+1
        row = f"[{pos}] "
        for suit in suits:
            if ace_positions[suit] == pos:
                row += f"{suit}  "
            else:
                row += "•  "
        if 1 <= pos <= track_length:
            card = track_cards[pos - 1]
            if flipped[pos - 1]:
                row += f" ← {card}"
            else:
                row += f" ← [??]"
        print(row)
    print("=" * 40)


# Game loop
while not winner:
    if not draw_pile:
        print("Deck exhausted — no winner!")
        break

    input("Press Enter to draw the next card...")

    card = draw_pile.popleft()

    if card == "JOKER":
        print("\n🃏 JOKER drawn! All Aces move back 1 space!")
        for suit in suits:
            ace_positions[suit] = max(0, ace_positions[suit] - 1)
        log.append("JOKER drawn → all Aces move back 1")
        display_board()
        continue

    rank, suit = card[:-1], card[-1]

    print(f"\nDrew {card}")
    if suit in ace_positions:
        ace_positions[suit] += 1
        print(f"Ace of {suit} moves to space {ace_positions[suit]}")
        log.append(f"{card} → Ace of {suit} to space {ace_positions[suit]}")
    else:
        print("Card doesn't affect any Ace.")

    display_board()

    # Flip cards if all Aces have passed a level
    for i in range(track_length):
        if not flipped[i] and all(pos > i for pos in ace_positions.values()):
            flipped[i] = True
            flipped_card = track_cards[i]
            flip_rank, flip_suit = flipped_card[:-1], flipped_card[-1]

            print(f"\n--- Flipping card at space {i + 1} ---")
            print(f"Flipped: {flipped_card}")
            if flip_suit in ace_positions:
                ace_positions[flip_suit] -= 1
                ace_positions[flip_suit] = max(0, ace_positions[flip_suit])
                print(f"Ace of {flip_suit} moves back to {ace_positions[flip_suit]}")
                log.append(f"Flipped {flipped_card} → Ace of {flip_suit} back to {ace_positions[flip_suit]}")
            else:
                print("No Ace affected.")
            display_board()
            input("Press Enter to continue...\n")

    # Check for winner
    for suit, pos in ace_positions.items():
        if pos > track_length:
            winner = suit
            print(f"\n🎉 Ace of {suit} wins the race!")
            log.append(f"Ace of {suit} wins!")
            break

# Final Summary
print("\n--- FINAL RESULTS ---")
for suit in suits:
    print(f"Ace of {suit}: Position {ace_positions[suit]}")

print("\n--- TRACK CARDS ---")
for i, card in enumerate(track_cards):
    status = "Flipped" if flipped[i] else "Face-down"
    print(f"Space {i + 1}: {card} ({status})")

print("\n--- LAST 10 LOG ENTRIES ---")
for entry in log[-10:]:
    print(entry)
