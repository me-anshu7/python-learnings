"""
======================================== Lesson 11: Basic Math: Arithmetic Operators ========================================
# print(20 + 10)  # 30
# print(20 - 10)  # 10
# print(20 / 10)  # 2
# print(20 * 10)  # 200

# current_ties = 15
# new_ties = 3
# total_ties = current_ties + new_ties
# print(total_ties)

# total_cost = 5 * new_ties
# print(total_cost)

# remaining_ties = total_ties - 10
# print(remaining_ties)

# ties_per_friend = remaining_ties / 4
# print(ties_per_friend)

# print(f"I have {current_ties + new_ties} ties in my collection.")
======================================== Lesson 11: Basic Math: Arithmetic Operators ========================================
"""

"""
======================================== Lesson 12: Type Checking and Type ========================================
# input() - always returns a string regardless what the user types
# Every value in Python has a type. We can get it using the type()

# cost = float("300")
# service_charge = "30"
# # print(cost + service_charge)  # 30030

# print(type(cost))
# print(cost)

# budget = float(input("What is your budget for the project? "))
# print(budget)
# print(type(budget))

# print(budget + 100)

# # Challenge: Build a simple paycheck calculator.
# # 1. Instead of hard coded values, prompt the user for their hourly_rate and hours_worked.
# # 2. Convert hourly_rate to a float and hours_worked to an integer.
# # 3. Type check both variables.
# # 4. Multiply them together and print the total pay.

# hourly_rate = float(input("What is your hourly rate? "))
# hours_worked = float(input("How many hours did you work? "))

# print(type(hourly_rate))
# print(type(hours_worked))

# total_pay = hourly_rate * hours_worked
# print(total_pay)
======================================== Lesson 12: Type Checking and Type ========================================
"""

"""
======================================== Lesson 13: PayUp App: Convert User Input ========================================
# # Challenge: Apply type conversion to the PayUp app.
# # 1. Wrap the appropriate input() calls in float() or int().
# # 2. Type check cost, service_charge, and group_size.
# # 3. Run the program and make sure everything still works as expected.

# event = input("What was the event or occasion? ")
# cost = float(input("How much was it? "))
# service_charge = int(
#     input(
#         "Was there a tip or a service charge? Enter a whole number (e.g. 20 for 20%): "
#     )
# )
# group_size = int(input("How many people were in your group? "))
# grand_total = float(cost) + float(service_charge)
# total_per_person = float(grand_total) / int(group_size)

# print()
# print("Welcome to PayUp!")
# print()
# print(f"Here's the breakdown for {event}:")
# print()
# print(f"Cost: ${cost}")
# print(f"Service charges: ${service_charge}")
# print(f"Group size: {group_size}")
# print(f"Grand total: ${grand_total}")
# print()
# print(f"Each person must PayUp: ${total_per_person}")

# print(type(cost))
# print(type(service_charge))
# print(type(group_size))
======================================== Lesson 13: PayUp App: Convert User Input ========================================
"""

"""
======================================== Lesson 14: PayUp App: Calculate the Expense Split ========================================
# event = input("What was the event or occasion? ")
# cost = float(input("How much was it? "))
# service_charge = int(
#     input(
#         "Was there a tip or a service charge? Enter a whole number (e.g. 20 for 20%): "
#     )
# )
# group_size = int(input("How many people were in your group? "))

# # Challenge: Calculate the Split
# #
# # 1. Calculate service_charge_total. The user enters a whole number percentage,
# #    so you'll need to convert it to a decimal and multiply it by cost to get the dollar amount.
# #    Save the result to service_charge_total. Check the hints.md file if you're unsure about the math!
# #
# # 2. Add cost and service_charge_total to get the grand total.
# #    Save it to grand_total
# #
# # 3. Divide grand_total by group_size to get total_per_person.

# # hints.md
# #
# # A percentage like 15% means "15 out of 100". To use it in a calculation, you first convert it to a decimal by dividing by 100:
# # 15 / 100 = 0.15
# #
# # Then multiply that decimal by the cost to get the dollar amount. Say your expense was $200:
# # 200 * 0.15 = 30
# # A 15% service charge on a $200 expense is $30.
# #
# # Python lets you do both steps in one line:
# # service_charge_total = cost * service_charge / 100
# #
# # Steps 2 and 3
# # Once you have service_charge_total, the rest is straightforward addition and division.

# service_charge_total = cost * service_charge / 100
# grand_total = cost + service_charge_total
# total_per_person = grand_total / group_size

# print()
# print("Welcome to PayUp!")
# print()
# print(f"Here's the breakdown for {event}:")
# print()
# print(f"Cost: ${cost}")
# print(f"Service charges: ${service_charge_total}")
# print(f"Group size: {group_size}")
# print(f"Grand total: ${grand_total}")
# print()
# print(f"Each person must PayUp: ${total_per_person}")
======================================== Lesson 14: PayUp App: Calculate the Expense Split ========================================
"""

"""
======================================== Lesson 15: PayUp App: Format Floats Inside F-Strings ========================================
# # Each person must PayUp: $76.66666666666667
# funds_remaining = 230.83838833333
# print(f"This month, I have ${funds_remaining:.2f} after I pay all of my bills.")
# # f -> tells python that we are formatting a float & the '.2' tells to display exactly 2 places.

# # Challenge: Clean up the PayUp display.
# # 1. Add :.2f to all monetary values in the print statements.

# event = input("What was the event or occasion? ")
# cost = float(input("How much was it? "))
# service_charge = int(
#     input(
#         "Was there a tip or a service charge? Enter a whole number (e.g. 20 for 20%): "
#     )
# )
# group_size = int(input("How many people were in your group? "))

# service_charge_total = cost * service_charge / 100
# grand_total = cost + service_charge_total
# total_per_person = grand_total / group_size

# print()
# print("Welcome to PayUp!")
# print()
# print(f"Here's the breakdown for {event}:")
# print()
# print(f"Cost: ${cost:.2f}")
# print(f"Service charges: ${service_charge_total:.2f}")
# print(f"Group size: {group_size}")
# print(f"Grand total: ${grand_total:.2f}")
# print()
# print(f"Each person must PayUp: ${total_per_person:.2f}")
======================================== Lesson 15: PayUp App: Format Floats Inside F-Strings ========================================
"""

"""
======================================== Lesson 16: PayUp App: Finishing Touches 2 ========================================
# percentage = "30%".strip("%")
# print(percentage)

======================================== Lesson 16: PayUp App: Finishing Touches 2 ========================================
"""
print("Welcome to PayUp!")

event = input("What was the event or occasion? ")
cost = float(input("How much was it? "))
service_charge = int(
    input(
        "Was there a tip or a service charge? Enter a whole number (e.g. 20 for 20%): "
    ).strip("%")
)
group_size = int(input("How many people were in your group? "))

service_charge_total = cost * service_charge / 100
grand_total = cost + service_charge_total
total_per_person = grand_total / group_size

print()
print(f"Here's the breakdown for {event}:")
print()
print(f"Cost: ${cost:.2f}")
print(f"Service charges: ${service_charge_total:.2f}")
print(f"Group size: {group_size}")
print(f"Grand total: ${grand_total:.2f}")
print()
print(f"Each person must PayUp: ${total_per_person:.2f}")
print()
