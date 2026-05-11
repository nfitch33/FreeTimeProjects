# AI is not too great, not sure whats going on but its always a loss

import random

# Constants
ranks = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A']
values = {
    '2': 2, '3': 3, '4': 4, '5': 5, '6': 6,
    '7': 7, '8': 8, '9': 9, '10': 10,
    'J': 10, 'Q': 10, 'K': 10, 'A': 11
}
count_values = {
    '2': 1, '3': 1, '4': 1, '5': 1, '6': 1,
    '7': 0, '8': 0, '9': 0,
    '10': -1, 'J': -1, 'Q': -1, 'K': -1, 'A': -1
}

def create_shoe(decks=6):
    shoe = ranks * 4 * decks
    random.shuffle(shoe)
    return shoe

def hand_value(hand):
    value = sum(values[card] for card in hand)
    aces = hand.count('A')
    while value > 21 and aces:
        value -= 10
        aces -= 1
    return value

def update_count(card, running_count):
    return running_count + count_values[card]

def estimate_decks_remaining(cards_remaining):
    return max(cards_remaining / 52.0, 1)

def get_true_count(running_count, cards_remaining):
    decks_remaining = estimate_decks_remaining(cards_remaining)
    return running_count / decks_remaining

# Simple basic strategy with double down
def basic_strategy(player_hand, dealer_upcard):
    total = hand_value(player_hand)
    if len(player_hand) == 2:
        if total == 11:
            if dealer_upcard not in ['A']:
                return 'double'
        elif total == 10:
            if dealer_upcard not in ['10', 'J', 'Q', 'K', 'A']:
                return 'double'
        elif total == 9:
            if dealer_upcard in ['3', '4', '5', '6']:
                return 'double'

    if total >= 17:
        return 'stand'
    elif 13 <= total <= 16:
        return 'stand' if dealer_upcard in ['2', '3', '4', '5', '6'] else 'hit'
    elif total == 12:
        return 'stand' if dealer_upcard in ['4', '5', '6'] else 'hit'
    else:
        return 'hit'

def player_play(shoe, player_hand, dealer_card, running_count, current_bet):
    doubled = False
    decision = basic_strategy(player_hand, dealer_card)

    if decision == 'double':
        # Only allowed on two cards
        if len(player_hand) == 2:
            card = shoe.pop()
            player_hand.append(card)
            running_count = update_count(card, running_count)
            doubled = True
            return player_hand, running_count, current_bet * 2, doubled

    # Play normally
    while True:
        decision = basic_strategy(player_hand, dealer_card)
        if decision == 'stand':
            break
        card = shoe.pop()
        player_hand.append(card)
        running_count = update_count(card, running_count)
        if hand_value(player_hand) > 21:
            break

    return player_hand, running_count, current_bet, doubled

def dealer_play(shoe, dealer_hand, running_count):
    while hand_value(dealer_hand) < 17:
        card = shoe.pop()
        dealer_hand.append(card)
        running_count = update_count(card, running_count)
    return dealer_hand, running_count

def simulate_blackjack(rounds=300, decks=6):
    shoe = create_shoe(decks)
    running_count = 0
    bankroll = 1000
    min_bet = 10
    max_bet = 200

    for round_num in range(1, rounds + 1):
        if len(shoe) < 52:
            shoe = create_shoe(decks)
            running_count = 0

        # Deal cards
        player_hand = [shoe.pop(), shoe.pop()]
        dealer_hand = [shoe.pop(), shoe.pop()]

        for card in player_hand + dealer_hand:
            running_count = update_count(card, running_count)

        true_count = get_true_count(running_count, len(shoe))

        # Dynamic bet sizing
        bet = min_bet
        if true_count >= 1:
            bet = min(min_bet * int(true_count), max_bet)

        # Player plays
        player_hand, running_count, final_bet, doubled = player_play(shoe, player_hand, dealer_hand[0], running_count, bet)

        player_total = hand_value(player_hand)

        if player_total > 21:
            bankroll -= final_bet
        else:
            dealer_hand, running_count = dealer_play(shoe, dealer_hand, running_count)
            dealer_total = hand_value(dealer_hand)

            if dealer_total > 21 or player_total > dealer_total:
                bankroll += final_bet
            elif player_total < dealer_total:
                bankroll -= final_bet
            # else: push

        action_str = "Double Down" if doubled else "Normal     "
        print(f"Round {round_num}: {action_str} | True Count={true_count:.2f} | Bet=${final_bet} | Bankroll=${bankroll}")

    print("\nFinal Bankroll:", bankroll)

simulate_blackjack(rounds=300)
