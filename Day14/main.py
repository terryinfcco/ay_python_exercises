# 100 Days of Python Day14 Higher-Lower Game

# Start by importing art and game-data
from art import logo, vs
from gamedata import data

# we're going to have to grab a random integer to access the data so import that.
from random import randint

# print (len(data))

# Grab A for the first time only

item_a_index = randint(0,len(data)-1)
# print(item_a_index)

# print (data[item_a_index]['name'])

correct = True
current_score = 0

while correct == True:
    
    # Grab b
    item_b_index = randint(0,len(data)-1)
    while item_b_index == item_a_index:
        item_b_index = randint(0,len(data)-1)
        
    print (logo)
    
    # Print the contestants

    print(f"Compare A: {data[item_a_index]['name']}, a {data[item_a_index]['description']}, {data[item_a_index]['country']} ")
    print (vs) 
    print(f"Against B: {data[item_b_index]['name']}, a {data[item_b_index]['description']}, {data[item_b_index]['country']} ")

    # Ask for an Answer
    
    selection = input("Who has more followers? Type 'A' or 'B': ")

    # Win or Lose?
    if (data[item_a_index]['follower_count'] > data[item_b_index]['follower_count']) and selection == 'A':
        current_score +=1
        print (f"For testing: A {data[item_a_index]['follower_count']} B {data[item_b_index]['follower_count']}")
        print (f"You're right. Current_score: {current_score}. ")
    elif (data[item_b_index]['follower_count'] > data[item_a_index]['follower_count']) and selection == 'B':
        current_score +=1
        print (f"For testing: B {data[item_b_index]['follower_count']} A {data[item_a_index]['follower_count']}")
        print (f"You're right. Current_score: {current_score}. ")
    else:
        print (f"For testing: A {data[item_a_index]['follower_count']} B {data[item_b_index]['follower_count']}")
        print(f"Sorry, that's wrong, final_score: {current_score}")
        correct = False
    item_a_index = item_b_index


