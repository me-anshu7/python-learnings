"""
======================================== Lesson 10: If-else ========================================
decibels = 20

if decibels > 89:
    print("Warning: Loud Environment!")
else:
    print("Noise levels acceptable.")

# Challenge: Quiz Pass or Fail
# You're building the results screen for an online course quiz. A student needs at least 60 points to pass.

# 1. Ask the student for their score and convert it to an int.
# 2. If their score is 60 points or higher, print that they passed.
# 3. Otherwise, print that they didn't pass this time.

score = int(input("Enter your quiz score: "))
if score >= 60:
    print("Congratulation! You passed! Nice work.")
else:
    print("You didn't pass this time, please try again.")
======================================== Lesson 10: If-else ========================================
"""

"""
======================================== Lesson 11: If-else-elif ========================================
test_score = 85

if test_score >= 90:
    print("A")
elif test_score >= 80:
    print("B")
elif test_score >= 70:
    print("C")
elif test_score >= 60:
    print("D")
else:
    print("F")

# Challenge: Wi-Fi Signal
# You're building a feature for a coffee shop that has spotty wi-fi. The feature should give customers a discount based on how many signal bars they're getting.
# Write an if/elif/else chain that prints a message for the customer's discount:
#   0 bars: "50% off, sorry about the Wi-Fi!"
#   1 or 2 bar: "25% off"
#   3 or 4 bars: "10% off"
#   5 bars: "Full bars, no discount today!"

signal = 3  # out of 5 bars

if signal == 0:
    print("50% off, sorry about the Wi-Fi!")
elif signal <= 2:
    print("25% off")
elif signal <= 4:
    print("10% off")
else:
    print("Full bars, no discount today!")
======================================== Lesson 11: If-else-elif ========================================
"""

"""
======================================== Lesson 12: String Methods ========================================
.strip()
.join()

# string methods don't change the original string, they return a new one
recipe = "chicken tikka masala"
header = recipe.upper()

print(recipe)  # chicken tikka masala
print(header)  # CHICKEN TIKKA MASALA

search = "PASTA CARBONARA"
print(search.lower())  # pasta carbonara

chef = "grace smith"
print(chef.title())  # Grace Smith

recipe = "    tiramisu    "
print(recipe.strip())  # tiramisu (All extra spaces removed)

raw = "    CHiCKen TIKKA MasALA"
query = raw.strip().lower()
print(query)  # chicken tikka masala

# Challenge: Data Cleanup
# You're building a sign-up form that tidies up whatever users type in.
# Each value below comes in messy. Figure out which string method (or methods)
# gets it to the clean verison, then print the result. Some need just one method,
# and some need two chained together:
# 1. promo_code     "spring25"              ->  "SPRING25"
# 2. full_name      "jamie rivera"          ->  "Jamie Rivera"
# 3. email          "   Jamie@Example.COM"  ->  "jamie@example.com"
# 4. display_name   "  the ROCK  "          ->  "The Rock"

promo_code = "spring25"
full_name = "jamie rivera"
email = "   Jamie@Example.COM"
display_name = "  the ROCK  "

print(promo_code.upper())
print(full_name.title())
print(email.strip().lower())
print(display_name.strip().title())
======================================== Lesson 12: String Methods ========================================
"""

"""
======================================== Lesson 13: Check Guess Project ========================================
# Challenge: Check if the Guess Is Correct
# Add interactivity so a player can either:
# a) skip the word and get the correct answer or
# b) guess the word and find out if they're correct.

# 1. Prompt the player for input and give them two options: type a guess or type 'skip' to skip the word.
# 2. Use string methods to clean the player's guess and improve the display:
#   - We want to be as forgiving as we can with the player's guess. Clean the player's guess so that capitalization and white spaces don't matter when comparing to the correct answer.
#   - Display the scrambled word in all caps so it stands out on screen.
# 3. Use if/elif/else to handle three cases:
#   - Player types "skip": Skipped! The word was 'apple'.
#   - Player's guess is correct: ✅ Correct!
#   - Player's guess is incorrect: ❌ Sorry, the word was 'apple'.

import random

words = ["synergize", "paradigm", "bandwidth"]
word = random.choice(words)

letters = list(word)
random.shuffle(letters)
scrambled_word = "".join(letters).upper()
print(f"Scrambled: {scrambled_word}")

guess = input("Guess the word (or type 'skip' to skip): ").strip().lower()

if guess == "skip":
    print(f"Skipped! The word was '{word}'")
elif guess == word:
    print("✅ Correct!")
else:
    print(f"❌ Sorry, the word was '{word}'.")
======================================== Lesson 13: Check Guess Project ========================================
"""

"""
======================================== Lesson 14: Truples ========================================
# 4682B4
steel_blue = (70, 130, 180)
print(steel_blue[0])
# Big difference between Tuples and Lists is that Tuples are immutable

# steel_blue[0] = 300  # TypeError: 'tuple' object does not support item assignment
# print(steel_blue[0])

# unpacking
red, green, blue = steel_blue
print(red)
print(green)
print(blue)

color_palette = [(70, 130, 180), (240, 128, 128), (60, 179, 113)]
print(color_palette[0])

red, green, blue = color_palette[0]
print(f"RGB: {red}, {green}, {blue}")

red, green, blue = color_palette[1]
print(f"RGB: {red}, {green}, {blue}")

# Challenge: Inventory Check
# Build an inventory display feature for a small office supply store.
# 1. Unpack the item and quantity for each entry in the list of tuples.
# 2. Print each item and it's quantity in this format: "notebooks: 42 in stock"

inventory = [("notebook", 42), ("pens", 130), ("staplers", 8)]

item, quantity = inventory[0]
print(f"{item}: {quantity} in stock")

item, quantity = inventory[1]
print(f"{item}: {quantity} in stock")

item, quantity = inventory[2]
print(f"{item}: {quantity} in stock")
======================================== Lesson 14: Truples ========================================
"""

"""
======================================== Lesson 15: Project: Add Hints ========================================
# Add Word Scramble Hints
# Challenge: Let the Player Ask for a Hint
# The word_bank below pairs each word with a hint. Wire up a 'hint' option
# so a stuck player can reveal the clue and then keep guessing.

# 1. Pick a random pair from word_bank and unpack it into word and hint.
# 2. Update the guess prompt so the player knows 'hint' is now an option.
# 3. If the player types 'hint', show them the hint, then ask them to guess again.
#   * Hint: this will require adding a second input prompt!
#   * Hint: keep the 'hint' check in its own seperate if, above the
#     skip/correct/wrong block. Skip, correct, and wrong all end the turn,
#     but a hint doesn't. Keeping it separate lets the game show the hint
#     and then still check the guess the player types next.
# 4. Optional: add a couple of your own word/hint pairs to the bank.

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

word, hint = random.choice(word_bank)
# print(word, hint)
letters = list(word)
random.shuffle(letters)
scrambled_word = "".join(letters).upper()

print(f"Scrambled: {scrambled_word}")

guess = input("Guess the word (or type 'hint' / 'skip'): ").strip().lower()

if guess == "hint":
    print()
    print(f"Hint: {hint}")
    print()
    guess = input("Your guess (or 'skip'): ").strip().lower()

if guess == "skip":
    print(f"Skipped! The word was '{word}'.")
elif guess == word:
    print("✅ Correct!")
else:
    print(f"❌ Sorry, the word was '{word}'.")
======================================== Lesson 15: Project: Add Hints ========================================
"""
