"""
======================================== Lesson 16: While Loops ========================================
count = 1

while count <= 5:
    if count == 3:
        break
    print(count)
    count += 1

TOTAL_LAPS = 10  # Python convention for a constant
lap = 1

while lap <= TOTAL_LAPS:
    print(f"Lap: {lap}")
    lap += 1

# Challenge: Boarding Passes
# You're building an airport app that prints a boarding pass for each
# passenger on a group booking.
# Write a while loop that prints one line per passenger, like this:
# "Printing boarding pass 1 of 5..."
# "Printing boarding pass 2 of 5..."
# ...and so on until the last passenger.

PASSENGERS = 5
passenger_num = 1
while passenger_num <= PASSENGERS:
    passenger_num += 1
    print(f"Printing boarding pass {passenger_num} of {PASSENGERS}...")
======================================== Lesson 16: While Loops ========================================
"""

"""
======================================== Lesson 17: Project: Add Game Loop ========================================
# Challenge: Add a Game Loop
# Right now the game ends after a single word. Add the ability to play multiple rounds and quit out of the game at any point.

# 1. Wrap the game code in a loop that runs for 5 rounds.
# 2. Display the round number at the beginning of each round.
# 3. Give the player a way to quit early by typing 'quit'.
#     * Hint: you'll want to break out of the loop when they do.

import random

word_bank = [
    ("standup", "Every morning, out fifteen-minute _____ meeting lasts until lunch."),
    ("syntax", "One missing bracket, and Python hits me with a _____ error."),
    (
        "debug",
        "I spent four hours trying to _____ my code. Turns out I was missing comma.",
    ),
    ("deploy", "It's Friday at 5pm, definitely the best time to _____ new code."),
    (
        "bandwidth",
        "Sorry boss, I can't take on more work. I just don't have the _____.",
    ),
    ("meeting", "That ninety-minute _____ could have been an email."),
    (
        "deadline",
        "Of course we'll hit the _____, no problem! Well, within a couple of days. Maybe a week.",
    ),
    (
        "backup",
        " We finally made a _____ of everything, the day after the laptop died.",
    ),
    ("server", "I'm getting a 500 error, which means the _____ is down again."),
    (
        "prototype",
        "It's just an early _____, so please ignore the clicking anywhere crashes it.",
    ),
]

ROUNDS = 5
round_num = 1

while round_num <= ROUNDS:
    word, hint = random.choice(word_bank)

    letters = list(word)
    random.shuffle(letters)
    scrambled_word = "".join(letters).upper()

    print()
    print(f"Round {round_num}")
    print()
    print(f"Scrambled: {scrambled_word}")
    print()

    guess = input("Guess the word (or type 'hint' / 'skip' / 'quit'): ").strip().lower()

    if guess == "hint":
        print()
        print(f"Hint: {hint}")
        print()
        guess = input("Your guess (or 'skip' / 'quit'): ").strip().lower()

    if guess == "quit":
        print("Thanks for playing!")
        break
    elif guess == "skip":
        print(f"Skipped! The word was '{word}'.")
    elif guess == word:
        print("✅ Correct!")
    else:
        print(f"❌ Sorry, the word was '{word}'.")

    round_num += 1
======================================== Lesson 17: Project: Add Game Loop ========================================
"""

"""
======================================== Lesson 18: Append ========================================
tasks = []

tasks.append("Send invoices")
tasks.append("Book the venue")
tasks.append("Reply to emails")

task_item = input("Add an item: ")
tasks.append(task_item)

print(tasks)  # ['Send invoices', 'Book the venue', 'Reply to emails']

# Challenge: Game Lobby
# You're building a multiplayer game. Players join the lobby one at a time.
# 1. Start with an empty list called lobby.
# 2. Append these players in order: "Xena", "Thor", "Merlin", "Ripley"
# 3. Print the final list.

lobby = []
lobby.append("Xena")
lobby.append("Thor")
lobby.append("Merlin")
lobby.append("Ripley")

print(lobby)
======================================== Lesson 18: Append ========================================
"""

"""
======================================== Lesson 19: While Loop ========================================
# While Loops and the "in" keyword
# BINGO!
bingo_numbers = ["B-7", "I-22", "N-33", "G-51", "O-68", "B-3", "I-19", "O-72"]
already_called = ["B-7", "I-22", "G-51"]

# print("B-7" in already_called)
# print("O-68" in already_called)

import random

pick = random.choice(bingo_numbers)

while pick in already_called:
    pick = random.choice(bingo_numbers)

print(f"Next call: {pick}")
already_called.append(pick)
print(already_called)

# Challenge: Raffle Drawing
# Build a feature that manages a charity raffle. The program picks a random winner but
# make sure nobody wins twice. If the random winner has already won a prize, keep
# drawing a random winner until you land on someone new.
# 1. Draw a random name from entrants.
# 2. If that name is already in winners, keep drawing until you get one that isn't.
# 3. Add the new winner to winners and print: "Winner: <name>"

entrants = ["Amara", "Diego", "Priya", "Leo", "Sofia", "Kwame"]
winners = ["Diego", "Sofia"]

import random

name = random.choice(entrants)

while name in winners:
    name = random.choice(entrants)

winners.append(name)
print(f"Winner: {name}")
======================================== Lesson 19: While Loop ========================================
"""

"""
======================================== Lesson 20: Avoid Repeat Words ========================================
# Challenge: Avoid Repeating Words
# Ensure that a word shows up no more than once per game.
# 1. Outside the game loop, make an empty list called `used` to track already used (word, hint) pairs.
# 2. Inside the game loop, write another loop that checks if the picked (word, hint) pair is already in `used`, and keeps re-picking until it finds an unused pair.
# 3. Once a fresh pair is found, append it to `used` so it won't come up again.
# 4. Test your game to make sure it plays five unique words.

import random

word_bank = [
    ("standup", "Every morning, out fifteen-minute _____ meeting lasts until lunch."),
    ("syntax", "One missing bracket, and Python hits me with a _____ error."),
    (
        "debug",
        "I spent four hours trying to _____ my code. Turns out I was missing comma.",
    ),
    ("deploy", "It's Friday at 5pm, definitely the best time to _____ new code."),
    (
        "bandwidth",
        "Sorry boss, I can't take on more work. I just don't have the _____.",
    ),
    ("meeting", "That ninety-minute _____ could have been an email."),
    (
        "deadline",
        "Of course we'll hit the _____, no problem! Well, within a couple of days. Maybe a week.",
    ),
    (
        "backup",
        " We finally made a _____ of everything, the day after the laptop died.",
    ),
    ("server", "I'm getting a 500 error, which means the _____ is down again."),
    (
        "prototype",
        "It's just an early _____, so please ignore the clicking anywhere crashes it.",
    ),
]

ROUNDS = 5
round_num = 1
used = []

while round_num <= ROUNDS:
    word, hint = random.choice(word_bank)

    while (word, hint) in used:
        word, hint = random.choice(word_bank)

    used.append((word, hint))

    letters = list(word)
    random.shuffle(letters)
    scrambled_word = "".join(letters).upper()

    print()
    print(f"Round {round_num}")
    print()
    print(f"Scrambled: {scrambled_word}")
    print()

    guess = input("Guess the word (or type 'hint' / 'skip' / 'quit'): ").strip().lower()

    if guess == "hint":
        print()
        print(f"Hint: {hint}")
        print()
        guess = input("Your guess (or 'skip' / 'quit'): ").strip().lower()

    if guess == "quit":
        print("Thanks for playing!")
        break
    elif guess == "skip":
        print(f"Skipped! The word was '{word}'.")
    elif guess == word:
        print("✅ Correct!")
    else:
        print(f"❌ Sorry, the word was '{word}'.")

    round_num += 1
======================================== Lesson 20: Avoid Repeat Words ========================================
"""
