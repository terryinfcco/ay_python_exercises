############### Blackjack Project #####################

#Difficulty Normal 😎: Use all Hints below to complete the project.
#Difficulty Hard 🤔: Use only Hints 1, 2, 3 to complete the project.
#Difficulty Extra Hard 😭: Only use Hints 1 & 2 to complete the project.
#Difficulty Expert 🤯: Only use Hint 1 to complete the project.

############### Our Blackjack House Rules #####################

## The deck is unlimited in size. 
## There are no jokers. 
## The Jack/Queen/King all count as 10.
## The the Ace can count as 11 or 1.
## Use the following list as the deck of cards:
## cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
## The cards in the list have equal probability of being drawn.
## Cards are not removed from the deck as they are drawn.
## The computer is the dealer.

##################### Hints #####################

#Hint 1: Go to this website and try out the Blackjack game: 
#   https://games.washingtonpost.com/games/blackjack/
#Then try out the completed Blackjack project here: 
#   http://blackjack-final.appbrewery.repl.run

import random

# Function to get a card
def get_card():
    # Returns one card for either the player or the computer.
    cards = [11,2,3,4,5,6,7,8,9,10,10,10,10]
    return cards[random.randint(0, 12)]

def get_score(list_to_sum):
    score = 0
    for x in range(0, len(list_to_sum)):
        # print (x, list_to_sum[x])
        score += list_to_sum[x]
    # But if score is > 21 and we have aces still valued at 11 change the first 11 to a 1 and recalculate
    if 11 in list_to_sum and score > 21:
        item_num = list_to_sum.index(11)
        list_to_sum[item_num] = 1
        score = 0
        for x in range(0, len(list_to_sum)):
        # print (x, list_to_sum])
            score += list_to_sum[x]
        
    return score
def play_blackjack():
    # Angela and her logos :-)
    from art import logo
    print (logo)

    still_playing = True
    

    while still_playing:
        same_hand = True
        player_cards=[]
        computer_cards=[]
        keep_going = input("Do you want to play a game of blackjack? Type 'y' or 'n': ")
        if keep_going == 'n':
            still_playing = False
        # get two cards for the player
        for x in range(0,2):
            # print (f"getting player card {x}")
          player_cards.append(get_card())
        
        player_score = get_score(player_cards)
        
        print(f"Your cards: {player_cards} current score: {player_score}" )

        # get two cards for the computer, but only show one.
        for x in range(0,2):
            computer_cards.append(get_card())
        computer_score = get_score(computer_cards)
        print(f"Computer's first card: {computer_cards[0]}")
        print(f"For testing: {computer_cards}")

        if get_score(computer_cards) == 21:
            print("Computer has blackjack and wins")
            same_hand = False
        elif get_score(player_cards) == 21:
            print("You have blackjack and win")
            same_hand = False
        # At this point the opening hands are dealt. 
        # Need to build the player's hand
        while same_hand:
            another_card = input("Do you want another card (y/n)")
            if another_card == "y":
                player_cards.append(get_card())
                player_score = get_score(player_cards)
                print(f"Your cards: {player_cards} current score: {player_score}" )
                if player_score > 21:
                    print(f"You busted {player_cards}, total score {player_score}")
                    same_hand = False
            else:
                same_hand = False
                    


play_blackjack()      