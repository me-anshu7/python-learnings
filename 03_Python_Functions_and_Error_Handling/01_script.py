"""
======================================== Lesson 2: Functions ========================================
import random


# Defining a function
def roll_dice():
    roll = random.randint(1, 6)
    print(f"You rolled {roll}!")


def throw_dice():
    roll_dice()
    roll_dice()


def show_welcome():
    print()
    print("Welcome to Dice Fight!")
    print()


def play_game():
    show_welcome()
    throw_dice()


# Calling a function
# roll_dice()
# roll_dice()
# roll_dice()
# roll_dice()
# throw_dice()

play_game()

# Challenge: Write some functions!
# You've very generously decided to pick up coffee for six of your favorite coworkers this morning.

# 1. Write a function announcing your coffee run.
# Example output: "I am headed to the coffee shop! Who wants latte?"

# 2. Write a function to calculate the total cost if you buy them each a latte for $5. In an f-string, print how many lattes and what the total comes to.
# Example output:
# 6 lattes comes to $30.

# 3. Your coworkers thank you profusely. To save a little time, write a function that prints "You're welcome!" twice, then call it as many times as you need to thank all six coworkers.

# 4. Put all your function calls in a new function called coffee_run(), and then call it to start your coffee run!


def announce_coffee_run():
    print("I am headed to the coffee shop! Who wants a latte?")


def calc_coffee_total():
    lattes = 6
    cost_per_cup = 5
    print(f"{lattes} lattes comes to ${lattes * cost_per_cup}.")


def say_welcome():
    print("You're welcome!")
    print("You're welcome!")


def coffee_run():
    announce_coffee_run()
    calc_coffee_total()
    say_welcome()
    say_welcome()
    say_welcome()


coffee_run()
======================================== Lesson 2: Functions ========================================
"""

"""
======================================== Lesson 3: Function Parameters ========================================
# def greet_jenny():
#     print("Welcome, Jenny!")


# def greet_marcus():
#     print("Welcome, Marcus!")


# def greet(name):
#     print(f"Welcome, {name}!")


# greet("Jenny")
# greet("Marcus")
# greet("Mary")
# greet("Sam")

# Difference between a parameter and an argument
# We define a function with a parameter. When we call a function we pass in an argument.


def greet(name, unread_messages):
    print(f"Welcome, {name}! You have {unread_messages} new messages.")


# greet("Jenny", 15)
# greet(
#     15, "Jenny"
# )  # Welcome, 15! You have Jenny new messages. (Order of arguments matter).

shop_name = "The Coffee Shop"


def show_welcome():
    print(f"Welcome to {shop_name}")


show_welcome()

# Challenge: Write two functions with parameters
# Write each function underneath its instructions, then call it with the values given.


# 1.Write a function called add_numbers that prints the sum of the two numbers you pass in.
#   Call it a couple of times with different numbers.
#   Example output:
#   add_numbers(2, 3)   print 5
#   add_numbers(10, 45) print 55

def add_numbers(num1, num2):
    print(num1 + num2)


add_numbers(2, 3)
add_numbers(10, 45)

# 2.  You've scrambled a word before: turn it into a list of letters, shuffle them, and
#     join them back together. Let's make that reusable. Write scramble(word) so it takes
#     any word and prints a scrambled version of it.
#     Example output:
#     scramble("python")    might print nohtyp

import random


def scramble(word):
    letters = list(word)
    random.shuffle(letters)
    print("".join(letters))


scramble("python")
======================================== Lesson 3: Function Parameters ========================================
"""

"""
======================================== Lesson 4: Return Values ========================================
import math


def slices_needed(guests):
    return guests * 2


def pizza_needed(slices):
    return math.ceil(slices / 8)


slices = slices_needed(10)
pizzas = pizza_needed(slices)

print(pizzas)

# Challenge: Returning functions
# For each function, save the result to a variable, then use the result to print an f-string

# 1. Write room_area(length, width) that returns the area of a room. Get the area of a
#     12 by 10 room.
#     Example output:
#     The room is 120 square feet.


def room_area(length, width):
    return length * width


area = room_area(12, 10)
print(f"The room is {area} square feet.")

# 2. Write add_tax(price) that returns a price with 8% tax added (multiply by 1.08). Get
#     the total for a $50 item.
#     Example output:
#     With tax, that comes to $54.0.


def add_tax(price):
    return price * 1.08


total = add_tax(50)
print(f"With tax, that comes to {total:.2f}.")

# 3. Write full_name(first, last) that returns a first and last name joined with a space.
#     Use it to build a name, then print a greeting with it.
#     Example output:
#     Welcome, Mike Reed!


def full_name(first, last):
    return first + " " + last


name = full_name("Mike", "Reed")
print(f"Welcome, {name}!")
======================================== Lesson 4: Return Values ========================================
"""
