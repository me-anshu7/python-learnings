"""
======================================== Lesson 3: Python: First Look ========================================
# # Variables
# host = "Scrimba"
# date = "April 20"
# dress_code = "Black tie"
# name = "Alice"

# print("=" * 40)
# print()
# print(f"    {name}, you are cordially invited to:")
# print()
# print("         LEARN PYTHON")
# print()
# print(f"    Hosted by: {host}")
# print(f"    Date: {date}")
# print(f"    Dress Code: {dress_code}")
# print()
# print("=" * 40)


# Challenge: Try out the code!
# 1. Change the program's variables so that the invitation prints your name and today's date
# 2. Change the dress code to "casual." No need to dress up to learn Python!
# 3. Run the Python file to check your work

host = "Scrimba"
date = "October 21"
dress_code = "Casual"
name = "Anshu"

print("=" * 40)
print()
print(f"    {name}, you are cordially invited to:")
print()
print("         LEARN PYTHON")
print()
print(f"    Hosted by: {host}")
print(f"    Date: {date}")
print(f"    Dress Code: {dress_code}")
print()
print("=" * 40)
======================================== Lesson 3: Python: First Look ========================================
"""

"""
======================================== Lesson 4: Store Information with Variables ========================================
# meal_total = 120
# print(meal_total)

# Challenge
# 1. Think of the last time you ate at a restaurant. How many people were you with?
#    Save that number to a variable called my_party.
# 2. Print my_party.
# 3. Turns out two more people showed up. Update my_party and print it again.

my_party = 3
print(my_party)

my_party = 5
print(my_party)
======================================== Lesson 4: Store Information with Variables ========================================
"""

"""
======================================== Lesson 5: Variables in Action ========================================
- Variable Naming: Python Variables should be lower case with words seperated by underscore.
- Variable names should be descriptive.
- Can not be words that have already claimed. Basically reserved keywords

meal_total = 100
tip = 15
# print(meal_total + tip)

grand_total = meal_total + tip
print(grand_total)

# Challenge

# 1. You and your friends just had dinner. Save the cost of the food to a variable called food_total.
# 2. Save the cost of the drinks to a separate variable called drinks_total.
# 3. Add them together and save the result to a variable called meal_total.
# 4. Print meal_total.
# 4 One friend didn't drink. Reduce drink_total by whatever amount makes sense, and print meal_total again. Did it update?

food_total = 150
drinks_total = 40
meal_total = food_total + drinks_total
print(meal_total)
======================================== Lesson 5: Variables in Action ========================================
"""

"""
======================================== Lesson 6: Strings ========================================
breakfast = "pancakes "
lunch = "salad "
dinner = "pizza "

meal_plan = breakfast + lunch + dinner
# print(meal_plan) # pancakessaladpizza

# meal_plan = breakfast + " " + lunch + " " + dinner
print(meal_plan)

# Challenge - Daily Planner
# Print a sentence that outlines your plan for today

# 1. Make three variables: morning, afternoon, and evening
# 2. To each variable, save a string containing one activity (taking a nap, skiing, etc).
# 3. Add each variable together and save to a variable called `plan_for_today`

# Here's an example of what your output should look like:
# "My plan for today is: 1. drink coffee 2. study Python 3. dance party"
# Hint: There's no magic to numbering the list, just include them in your strings!

morning = "1. drink coffee "
afternoon = "2. study Python "
evening = "3. dance party"

plan_for_today = "My plan for today is: " + morning + afternoon + evening
print(plan_for_today)
======================================== Lesson 6: Strings ========================================
"""

"""
======================================== Lesson 7: String Formatting with f-Strings ========================================
name = "Treasure"
color = "blue"
restaurant = "Beau Thai"

about_me = f"My name is {name}, my favourite color is {color}, and my favourite place to eat is {restaurant}."
print(about_me)

# Challenge: Excuse Generator

# Don't feel like going out tonight? Write a program that generates excuses for why you have to stay in.
# 1. Define these variables: first_name, event, number, noun, and verb. Use whatever values you want, as long as they match the format.
# 2. Write an f-string using your variables that generates a one-sentence excuse. Here's an example of what your output should look like:
# "Sorry [Ted], I can't go to [the movies] - I have [345] [bees] to [crochet] and honestly it's taking longer than expected."
# 3. Print it! Change some or all of the values to create a new excuse. Print again.

first_name = "Jim"
event = "bowling"
number = 2
noun = "homeworks"
verb = "finish"

excuse = f"Sorry {first_name}, I can't go to the {event} - I have {number} {noun} to {verb} and honestly it's taking longer that expected."
print(excuse)
======================================== Lesson 7: String Formatting with f-Strings ========================================
"""

"""
======================================== Lesson 8: PayUp App: Display a Summary ========================================
# Challenge: Create the output display for the PayUp app.

# 1. Check out the example output in `example_output.md`
# 2. Define a variable for each item: event name, cost, service charge, group size, grand total and total per person. Use made-up values for now - we'll do the math later!
# 3. Build the display line by line using print() and f-strings.
# 4. Run it and make sure it matches the examples.

# example_output.md
# Welcome to PayUp!

# Here's the breakdown for dinner at Pizza Express

# Cost: $300
# Service charges: $30
# Group size: 3
# Grand total: $330

# Each person must PayUp: $110.0

event_name = "dinner at Pizza Express"
cost = 300
service_charge = 30
group_size = 3
grand_total = cost + service_charge
total_per_person = grand_total / group_size

print("Welcome to PayUp!")
print()
print(f"Here's the breakdown for {event_name}:")
print()
print(f"Cost: ${cost}")
print(f"Service charges: ${service_charge}")
print(f"Group size: {group_size}")
print(f"Grand total: ${grand_total}")
print()
print(f"Each person must PayUp: ${total_per_person}")

======================================== Lesson 8: PayUp App: Display a Summary ========================================
"""

"""
======================================== Lesson 9: Capture User Input ========================================
name = input("What is your name? ")
print(f"Nice to meet you, {name}")

# Challenge: Update the Excuse Generator to accept user input.

# Right now all the variables are hardcoded. Let's fix that.
# 1. Replace each variable's value with an input() prompt.
# 2. Print and test - make sure your output still looks like this:
#       "Sorry [Ted], I can't go to [the movies] - I have [345] [bees] to [crochet] and honestly it's taking longer than expected."

first_name = input("Who is the excuse for? ")
event = input("What's the event? ")
number = input("Enter a number: ")
noun = input("Enter a plural noun: ")
verb = input("Enter a verb: ")

excuse = f"Sorry {first_name}, I can't go to the {event} - I have {number} {noun} to {verb} and honestly it's taking longer that expected."
print(excuse)
======================================== Lesson 9: Capture User Input ========================================
"""

"""
======================================== Lesson 10: PayUp App: Get Input from Users ========================================

# Challenge: Gather Input from Users

# We need four things from the user:

# - The name of the event or occasion
# - The cost
# - The tip or service charge
# - How many people are splitting the bill

# 1. Replace the hardcoded values for event, cost, service_charge, and group_size with input() prompts
# 2. Keep grand_total and total_per_person hardcoded for now. They won't be entered by the user.
# 3. Run the program and make sure your prompts are clear and the display looks right.

event_name = input("What was the event or occasion? ")
cost = input("How much was it? ")
service_charge = input(
    "Was there a tip or a service charge? Enter a whole number (e.g. 20 for 20%): "
)
group_size = input("How many people were in your group? ")
grand_total = float(cost) + float(service_charge)
total_per_person = float(grand_total) / int(group_size)

print()
print("Welcome to PayUp!")
print()
print(f"Here's the breakdown for {event_name}:")
print()
print(f"Cost: ${cost}")
print(f"Service charges: ${service_charge}")
print(f"Group size: {group_size}")
print(f"Grand total: ${grand_total}")
print()
print(f"Each person must PayUp: ${total_per_person}")

======================================== Lesson 10: PayUp App: Get Input from Users ========================================
"""
