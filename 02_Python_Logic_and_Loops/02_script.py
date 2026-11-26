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
======================================== Lesson 11: If-else-elif ========================================
======================================== Lesson 11: If-else-elif ========================================
"""


"""
======================================== Lesson 11: If-else-elif ========================================
======================================== Lesson 11: If-else-elif ========================================
"""
