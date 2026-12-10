# Dictionary lesson - Silent Auction
# Need to be able to clear the screen
from os import system
# Need a dictionary to hold bids, key will be "Name", value will be bid amount in dollars
bids = {}

# Need to know when we've entered the last bid. Starts out being False 
bidding_over = False

# Loop to get the bids
while bidding_over == False:
    name = input("Enter your name: ")
    dollar_amount = int(input("Enter your bid in dollars: $"))
    # Enter the bid into the dictionary
    bids[name] = dollar_amount
    # Now see if we're done
    are_we_done = input("Are you the last bidder? (y/n)")
    if are_we_done == "y":
        highest_bid = 0
        winning_bidder = ""
        for bidder in bids:
            if bids[bidder] > highest_bid:
                highest_bid = bids[bidder]
                winning_bidder = bidder 
        print (f'{winning_bidder} wins with a bid of ${highest_bid}')

        bidding_over = True
    elif are_we_done == "n":
        system('clear')
