import random

def three_card_monte():
    cards = ['King', 'Queen', 'Ace']  # The cards, 'King' is the winning card
    winning_card = 'King'
    
    print("Welcome to Three Card Monte!")
    print("The cards are: 1, 2, and 3.")
    print("Try to guess which card is the King.")
    
    # Shuffle the cards
    random.shuffle(cards)
    
    # Get the player's guess
    guess = input("Pick a card number (1, 2, or 3): ")
    
    # Validate input
    if guess not in ['1', '2', '3']:
        print("Invalid choice! Please pick 1, 2, or 3.")
        return
    
    guess = int(guess) - 1  # Convert to zero-based index
    
    # Reveal results
    print(f"You picked card number {guess + 1}.")
    print(f"The cards were: {cards}")
    
    if cards[guess] == winning_card:
        print("Congratulations! You found the King!")
    else:
        print("Sorry, you lost. Better luck next time!")

if __name__ == "__main__":
    three_card_monte()
