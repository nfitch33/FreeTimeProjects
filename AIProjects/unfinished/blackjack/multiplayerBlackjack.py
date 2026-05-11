#code is not finished, bugs and no split function

import random

# Constants
suits = ['Hearts', 'Diamonds', 'Clubs', 'Spades']
ranks = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'Jack', 'Queen', 'King', 'Ace']
values = {'2': 2, '3': 3, '4': 4, '5': 5, '6': 6, '7': 7, '8': 8, '9': 9,
          '10': 10, 'Jack': 10, 'Queen': 10, 'King': 10, 'Ace': 11}

def create_deck():
    deck = [(rank, suit) for rank in ranks for suit in suits]
    random.shuffle(deck)
    return deck

def calculate_hand_value(hand):
    value = sum(values[card[0]] for card in hand)
    aces = [card for card in hand if card[0] == 'Ace']
    while value > 21 and aces:
        value -= 10
        aces.pop()
    return value

def display_hand(hand, name, reveal_all=True):
    if name == "Dealer" and not reveal_all:
        print(f"{name}'s hand: [{hand[0][0]} of {hand[0][1]}, Hidden]")
    else:
        cards = ', '.join([f"{rank} of {suit}" for rank, suit in hand])
        print(f"{name}'s hand: [{cards}] → Total: {calculate_hand_value(hand)}")

def get_bet(score, player_name):
    while True:
        try:
            bet = int(input(f"{player_name}, you have {score} points. Place your bet (or 0 to quit): "))
            if bet == 0:
                return 0
            elif 0 < bet <= score:
                return bet
            else:
                print("Invalid bet amount.")
        except ValueError:
            print("Please enter a valid number.")

def player_turn(deck, player_name, score, initial_hand):
    hand = initial_hand[:]
    current_bet = 0
    busted = False
    blackjack = False

    # Display initial hand
    print(f"\n{player_name}'s cards:")
    display_hand(hand, player_name)

    # Check for initial blackjack
    if calculate_hand_value(hand) == 21:
        print("Blackjack! You win 1.5x your bet!")
        blackjack = True
        return score + int(current_bet * 1.5), current_bet, hand, blackjack

    first_turn = True
    while True:
        options = ['hit', 'hold']
        if first_turn and score >= current_bet:
            options.append('double')

        choice = input(f"{player_name}, choose an action ({'/'.join(options)}): ").strip().lower()

        if choice == 'hit':
            card = deck.pop()
            hand.append(card)
            print(f"You drew: {card[0]} of {card[1]}")
            display_hand(hand, player_name)
            if calculate_hand_value(hand) > 21:
                print("Bust! You lose your bet.")
                busted = True
                score -= current_bet
                break
        elif choice == 'hold':
            break
        elif choice == 'double' and 'double' in options:
            if score >= current_bet:
                current_bet *= 2
                card = deck.pop()
                hand.append(card)
                print(f"You doubled down and drew: {card[0]} of {card[1]}")
                display_hand(hand, player_name)
                if calculate_hand_value(hand) > 21:
                    print("Bust! You lose your double bet.")
                    busted = True
                    score -= current_bet
                break
            else:
                print("Not enough points to double down.")
        else:
            print("Invalid choice. Try again.")

        first_turn = False

    return score, current_bet, hand, blackjack or busted

def dealer_turn(deck, dealer_hand):
    print("\nDealer's turn:")
    display_hand(dealer_hand, "Dealer", reveal_all=True)
    while calculate_hand_value(dealer_hand) < 17:
        card = deck.pop()
        dealer_hand.append(card)
        print(f"Dealer drew: {card[0]} of {card[1]}")
        display_hand(dealer_hand, "Dealer", reveal_all=True)
    return dealer_hand

def play_blackjack():
    print("=== Welcome to Multiplayer Blackjack! ===")

    # Number of players
    while True:
        try:
            num_players = int(input("Enter number of players (1-10): "))
            if 1 <= num_players <= 10:
                break
            else:
                print("Please enter a number between 1 and 10.")
        except ValueError:
            print("Please enter a valid number.")

    players = []
    scores = []
    for i in range(num_players):
        name = input(f"Enter name for Player {i+1}: ").strip()
        if not name:
            name = f"Player{i+1}"
        players.append(name)
        scores.append(1000)  # Starting points

    while True:
        active_players = [i for i, s in enumerate(scores) if s > 0]
        if not active_players:
            print("\nAll players are out of points. Game over!")
            break

        deck = create_deck()
        dealer_hand = [deck.pop(), deck.pop()]

        print("\n--- New Round ---")
        print("Dealer shows:")
        display_hand(dealer_hand, "Dealer", reveal_all=False)

        # 1. All players place bets
        bets = []
        for i in active_players:
            bet = get_bet(scores[i], players[i])
            if bet == 0:
                print(f"{players[i]} has left the game.")
                scores[i] = 0
                bets.append(None)
            else:
                bets.append(bet)

        # Remove players who quit before the round
        active_players = [i for i in active_players if bets[i] is not None]
        if not active_players:
            print("All players left. Ending game.")
            break

        # 2. Deal initial hands to all active players
        player_hands = {}
        for i in active_players:
            player_hands[i] = [deck.pop(), deck.pop()]

        # 3. Each player takes their turn
        results = {}
        for i in active_players:
            print(f"\n{players[i]}'s turn (Score: {scores[i]} points, Bet: {bets[i]})")
            score, bet, hand, ended = player_turn(deck, players[i], scores[i], player_hands[i])
            results[i] = {
                'score': score,
                'bet': bet if bet else bets[i],  # Use original bet if player_turn returned 0 bet
                'hand': hand,
                'ended': ended
            }
            scores[i] = score

        # Dealer's turn
        dealer_hand = dealer_turn(deck, dealer_hand)
        dealer_total = calculate_hand_value(dealer_hand)

        # Results
        for i in active_players:
            res = results[i]
            player_total = calculate_hand_value(res['hand'])
            bet = res['bet']
            ended = res['ended']

            print(f"\n--- Results for {players[i]} ---")
            display_hand(res['hand'], players[i])
            display_hand(dealer_hand, "Dealer")

            if ended and player_total == 21 and len(res['hand']) == 2:
                # Player got blackjack, payout was already handled
                print("Blackjack payout already applied.")
                continue
            if ended and player_total > 21:
                # Player busted, loss handled already
                print(f"{players[i]} busted and lost {bet} points.")
                continue

            if dealer_total > 21:
                print("Dealer busts! You win!")
                scores[i] += bet
            elif player_total > 21:
                print("You busted earlier. You lose your bet.")
                scores[i] -= bet
            elif player_total > dealer_total:
                print("You beat the dealer! You win!")
                scores[i] += bet
            elif player_total == dealer_total:
                print("Push! Bet returned.")
                # No score change
            else:
                print("Dealer wins. You lose your bet.")
                scores[i] -= bet

            print(f"{players[i]}'s score: {scores[i]} points")

        # Ask if players want to continue
        for i in active_players:
            if scores[i] <= 0:
                print(f"{players[i]} is out of points and eliminated.")
                continue
            cont = input(f"{players[i]}, do you want to continue playing? (y/n): ").strip().lower()
            if cont != 'y':
                print(f"{players[i]} has left the game.")
                scores[i] = 0

        if all(s <= 0 for s in scores):
            print("\nAll players have left or lost their points. Game over!")
            break

if __name__ == "__main__":
    play_blackjack()
