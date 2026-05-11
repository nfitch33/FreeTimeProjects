# not finished, missing split function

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

def play_blackjack():
    player_score = 1000
    print("\n=== Welcome to Blackjack! ===")

    while player_score > 0:
        print(f"\nYou currently have {player_score} points.")
        # Ask for bet
        while True:
            try:
                bet = int(input("Place your bet (or 0 to quit): "))
                if bet == 0:
                    print("Thanks for playing!")
                    return
                elif 0 < bet <= player_score:
                    break
                else:
                    print("Invalid bet amount.")
            except ValueError:
                print("Please enter a valid number.")

        original_bet = bet
        current_bet = bet  # This can change if player doubles down
        deck = create_deck()
        player_hand = [deck.pop(), deck.pop()]
        dealer_hand = [deck.pop(), deck.pop()]
        player_busted = False

        display_hand(player_hand, "Player")
        display_hand(dealer_hand, "Dealer", reveal_all=False)

        # Check for initial Blackjack
        if calculate_hand_value(player_hand) == 21:
            print("Blackjack! You win 1.5x your bet!")
            player_score += int(current_bet * 1.5)
            continue

        # Player Turn
        first_turn = True
        while True:
            options = ['hit', 'hold']
            if first_turn and values[player_hand[0][0]] == values[player_hand[1][0]]:
                options.append('split')
            if first_turn and player_score >= original_bet:
                options.append('double')

            choice = input(f"\nChoose an action ({'/'.join(options)}): ").strip().lower()

            if choice == 'hit':
                card = deck.pop()
                player_hand.append(card)
                print(f"\nYou drew: {card[0]} of {card[1]}")
                display_hand(player_hand, "Player")
                if calculate_hand_value(player_hand) > 21:
                    print("Bust! You lose your bet.")
                    player_busted = True
                    player_score -= current_bet
                    break
            elif choice == 'hold':
                break
            elif choice == 'double' and 'double' in options:
                if player_score >= original_bet:
                    #player_score -= original_bet  # Deduct the extra bet only
                    current_bet = original_bet * 2  # Double the bet amount
                    card = deck.pop()
                    player_hand.append(card)
                    print(f"\nYou doubled down and drew: {card[0]} of {card[1]}")
                    display_hand(player_hand, "Player")
                    if calculate_hand_value(player_hand) > 21:
                        print("Bust! You lose your double bet.")
                        player_score -= current_bet
                        player_busted = True
                    # End turn immediately after one card on double down
                    break
                else:
                    print("Not enough points to double down.")
            elif choice == 'split' and 'split' in options:
                print("\nSplit not implemented. Continuing with one hand.")
            else:
                print("Invalid choice. Try again.")

            first_turn = False

        if player_busted:
            continue

        # Dealer Turn
        print("\nDealer's Turn...")
        display_hand(dealer_hand, "Dealer", reveal_all=True)
        while calculate_hand_value(dealer_hand) < 17:
            card = deck.pop()
            dealer_hand.append(card)
            print(f"Dealer drew: {card[0]} of {card[1]}")
            display_hand(dealer_hand, "Dealer", reveal_all=True)

        # Final outcome
        player_total = calculate_hand_value(player_hand)
        dealer_total = calculate_hand_value(dealer_hand)

        print("\n=== Final Results ===")
        display_hand(player_hand, "Player")
        display_hand(dealer_hand, "Dealer")
                
        if dealer_total > 21 or (player_total > dealer_total and player_score <= 21):
            print(f"You win! You gain {current_bet} points.")
            player_score += current_bet
        elif player_total == dealer_total:
            print("Push (Draw)! Your bet is returned.")
            # No score change on push
        elif choice == "hold":
            if dealer_total < player_total and player_total <= 21:
                print("held")
                player_score += current_bet
            else: 
                player_score -= current_bet
                print(f"You lose {current_bet} points.")
        elif choice == "double": 
            if dealer_total < player_total and player_total <= 21:
                print("double")
                player_score += current_bet
            else: 
                player_score -= current_bet
                print(f"You lose {current_bet} points.")
        else:
            print("Dealer won")
            player_score -= current_bet  

    print("\nYou're out of points. Game over!")

if __name__ == "__main__":
    play_blackjack()
