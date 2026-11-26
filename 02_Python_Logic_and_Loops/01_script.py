"""
======================================== Lesson 2: Python Lists, Part 1 ========================================
# word1 = "apple"
# word2 = "orange"
# word3 = "banana"

# Store multiple values at one place. Lists can hold any datatype
fruits = ["orange", "apple", "banana"]
ratings = [8, 9, 10]
prices = [3.99, 4.99, 5.99]
scores = [[2, 3], [4, 5, 6], [77, 88, 99]]
mood = ["☀️", "❤️", "🌈"]

print(fruits)

# # Challenge: Portfolio Data
# # You need some data to populate your personal portfolio site.

# # 1. Create a list called `skills` with 3 skills you have (or want to learn).
# # 2. Create a list called `years` with how many years you've spent on each skill.
# # 3. Create a list called `about_me` with atleast 3 emojis that say something about your personality or hobbies. You can open emoji picker to browse and insert emojis using these keyboard shortcuts:
# # Mac: Control + Command + Space
# # Windows: Windows + Period
# # 4. Print all three lists.

# skills = ["DSA", "System Design", "ML/AI"]
# years = [1, 0, 0]
# about_me = ["🏍️", "😵‍💫", "🏸"]

# print(skills)
# print(years)
# print(about_me)
======================================== Lesson 2: Python Lists, Part 1 ========================================
"""

"""
======================================== Lesson 3: Lists, Part 2 ========================================
playlist = ["Bohemian Rhapsody", "Hey Jude", "Dancing Queen"]

print(playlist[0])
print(playlist[1])
print(playlist[2])

print(playlist[-1])  # Last item in the list
print(playlist[-2])  # Item before Last in the list

top_song = playlist[0]
print(f"Now Playing: {top_song}")

# Challenge: Build a Support Queue
# You're building a help desk feature that shows who's waiting in line for support.

# Use indexing to print a status display that looks like this:
#
#   Now helping: Ada
#   Next in line: Grace
#   Just added: Alan
#
# "Now helping" is the first person in line, "Next in line" is second, and "Just added" is the last person in the queue.

tickets = ["Ada", "Grace", "Linus", "Margaret", "Alan"]

now_helping = tickets[0]
next_in_line = tickets[1]
just_added = tickets[-1]

print(f"Now helping: {now_helping}")
print(f"Next in line: {next_in_line}")
print(f"Just added: {just_added}")
======================================== Lesson 3: Lists, Part 2 ========================================
"""

"""
======================================== Lesson 4: The list() function ========================================
print("listen"[3])  # access -> 't'
# list(str) -> pass in a string and it will the string into individual characters

first_word = list("listen")
second_word = list("silent")
print(sorted(first_word))
print(sorted(second_word))

# Challenge: Anagram Check
# Anagram are two words made from the exact same letters rearranged, like "listen" and "silent"
# For each pair below, split both words into lists, sort them, and print the results. If the two lists match, the words are anagram.

# 1. "earth" and "heart"
# 2. "below" and "elbow"
# 3. "night" and "tight"

earth = list("earth")
heart = list("heart")
print(sorted(earth))
print(sorted(heart))

below = list("below")
elbow = list("elbow")
print(sorted(below))
print(sorted(elbow))

night = list("night")
tight = list("tight")
print(sorted(night))
print(sorted(tight))
======================================== Lesson 4: The list() function ========================================
"""

"""
======================================== Lesson 5: Random ========================================
# The random module
# A module is a file containing Python code that you can import and use in your own programs.
import random

lunch_spots = ["Thai Palace", "Burrito Bar", "Noodle House"]
print(random.choice(lunch_spots))

random.shuffle(lunch_spots)  # random.shuffle -> Changes the original list
print(lunch_spots)  # sorted() function hands a copy of the list (after sorting it)

# Challenge: Turn Order
# You're building a feature for a board game app that sets up each match.
# At the start of a game, you need to put the players in a random turn order,
# and also randomly choose one player to deal the cards.

# 1. Shuffle the players into a random turn order, then print the list.
# 2. Randomly choose one player to be the dealer and print:
#   "<name> deals first"

import random

players = ["Mara", "Devon", "Priya", "Leo"]
random.shuffle(players)
print(players)

card_dealer = random.choice(players)
print(f"{card_dealer} deals first")
======================================== Lesson 5: Random ========================================
"""

"""
======================================== Lesson 6: The join() function ========================================
# join() function transfroms a list into a string, joins list items with a seperator
result = ", ".join(["peace", "love", "happiness"])
print(result)

# Challenge: Four Joiners

# 1. Join ["mysite.com", "products", "sale"] with "/" to build a URL path
# 2. Join ["2026", "05", "29"] with "-"to format a data
# 3. Join ["hip", "hip", "hooray"] with " " for the crowd
# 4. Join `letters` into a single word with no separator.

letters = ["p", "y", "t", "h", "o", "n"]

url = "/".join(["mysite.com", "products", "sale"])
date = "-".join(["2026", "05", "29"])
cheer = " ".join(["hip", "hip", "hooray"])
word = "".join(letters)

print(url)
print(date)
print(cheer)
print(word)
======================================== Lesson 6: The join() function ========================================
"""

"""
======================================== Lesson 7: Scrambler Project ========================================
# Challenge: Scramble a Word
# 1. Create a game file named `jargon_jumble.py`
# 2. Create a list of at least 3 words and save to a variable called `words`
# 3. Use random.choice() to pick up a word from the list
# 4. Use list(), random.shuffle(), and "".join() to scramble the word
# 5. Print the scrambled word

import random

words = ["synergize", "paradigm", "bandwidth"]
word = random.choice(words)
print(word)

letters = list(word)
random.shuffle(letters)
scrambled_word = "".join(letters)
print(f"Scrambled: {scrambled_word}")
======================================== Lesson 7: Scrambler Project ========================================
"""

"""
======================================== Lesson 8: Equality Operator ========================================
# These all were entered in python REPL - type "python" to enter into python REPL
"apple" == "apple"
True # True - this is not a string but a new data type (in python) called as Boolean (first letter always capital)
"apple" == "orange"
False
"apple" == "Apple"
False
"cat" != "dog"- non equality operator
True
5 == 5
True
5 != 5
False
5 == 6
False
5 != 6 
True
exit() - quit REPL

password = "SECRET"
user_password = input("Enter your password: ")
print(password == user_password)
print(password != user_password)

# Challenge: Discount Code
# You're building a promo code checker for an online shop, so a shopper can enter a code and find out whether it unlocks the flash sale discount.

# 1. Prompt the user to enter a promo code. Hint: use an input() prompt.
# 2. Print whether the user's input is equal to promo_code.
# 3. Print whether the user's input is NOT equal to promo_code.
# 4. Enter both "FLASH50" and "flash50" as a prompt. Notice that because == is case-sensitive, the results will flip.

promo_code = "FLASH50"
user_code = input("Enter your promo code: ")
print(user_code == promo_code)
print(user_code != promo_code)
======================================== Lesson 8: Equality Operator ========================================
"""

"""
======================================== Lesson 9: Comparison Operator ========================================
# REPL
10 > 5
True
3 < 1
False
10 > 10
False
10 >= 10
True
exit()

age = 20
is_adult = age >= 18
print(is_adult)

print(f"Is Old Enough: {age >= 18}")
print("banana" < "cherry")

# Challenge: Comparison Checks
# Apps often compare numbers to decide what to show a user. Using the values below, use comparison operators inside f-string to print a labeled result for each check. Your output should look like this:
#   Has unread messages (more than 0): False
#   Old enough to rent a car (25 or older): True
#   Under the $50 free-shipping minimum: True
#   Sold out (0 or fewer tickes left): False

unread_messages = 0
age = 25
cart_total = 45
tickets_left = 8

print(f"Has unread messages (more than 0): {unread_messages > 0}")
print(f"Old enough to rent a car (25 or older): {age >= 25}")
print(f"Under the $50 free-shipping minimum: {cart_total < 50}")
print(f"Sold out (0 or fewer tickes left): {tickets_left <= 0}")
======================================== Lesson 9: Comparison Operator ========================================
"""
