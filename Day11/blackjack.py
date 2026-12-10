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
import sys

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
    # Angela and her ascii art :)
    from art import logo
    print (logo)

    still_playing = True

    keep_going = input("Do you want to play a game of blackjack? Type 'y' or 'n': ")
    if keep_going == 'n':
        print ("Thanks for Playing")
        still_playing = False
        sys.exit()
    while still_playing:
        same_hand = True
        player_cards=[]
        computer_cards=[]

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
        # print(f"For testing: {computer_cards}")

        if get_score(computer_cards) == 21:
            input("Computer has blackjack and wins. Press Enter to Continue")
            play_blackjack()
        elif get_score(player_cards) == 21:
            print("You have blackjack and win. Press Enter to Continue")
        # At this point the opening hands are dealt.
        # Need to build the player's hand
        player_loop = True
        while player_loop:
            another_card = input("Do you want another card (y/n)")
            if another_card == "y":
                player_cards.append(get_card())
                player_score = get_score(player_cards)
                print(f"Your cards: {player_cards} current score: {player_score}" )
                if player_score > 21:
                    print(f"You busted {player_cards}, total score {player_score}")
                    input("Press Enter to Continue")
                    play_blackjack()
            else:
                player_loop = False
        computer_loop = True
        while computer_loop:
            if computer_score < 17:
                computer_cards.append(get_card())
                computer_score = get_score(computer_cards)
                # print(f"Computer cards: {computer_cards} computer score {computer_score}")
                if computer_score > 21:
                    print(f"Computer busted {computer_cards}, total score: {computer_score}")
                    input("Press Enter to Continue")
                    play_blackjack()
            else:
                computer_loop = False
        # At this point the computer and the player both have their final cards.
        # Neither player has busted, so just compare the scores.
        if computer_score > player_score:
            print(f"Computer wins {computer_cards}, total score: {computer_score}")
            print(f"You lost {player_cards}, total score {player_score}")
            input("Press Enter to Continue")
            play_blackjack()
        elif player_score > computer_score:
            print(f"You win {player_cards}, total score: {player_score}")
            print(f"Computer lost {computer_cards}, total score {computer_score}")
            input("Press Enter to Continue")
            play_blackjack()
        else:
            print(f"It's a draw - Player: {player_cards}, total score: {player_score}")
            print(f"Computer: {computer_cards}, total score {computer_score}")
            input("Press Enter to Continue")
            play_blackjack()
play_blackjack()