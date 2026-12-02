"""
======================================== Lesson 6: For Loops, Part 1 ========================================
guests = ["Marcus", "Lena", "Sarah", "Priya"]

for guest in guests:
    print(f"Welcome, {guest}!")

print("That's everyone!")

# Challenge: Award Night!
# It's awards night, and here are the nominees for Best New App. The list can grow or shrink year to year, so your program shouldn't care how many names are on it.

nominees = ["PixelPal", "TaskTanic", "SnackMap", "MoodTunes"]

# 1. Loop over the nominees and print each one on its own line, formatted like the example below so it reads like a real program.
#   Each line should look like:
#   Nominated for Best New App: PixelPal
for nominee in nominees:
    print(f"Nominated for Best New App: {nominee}!")

# 2. After the loop, print one closing line: "And those are your nominees!"
#   It should print just once, after all the names.
print("And those are your nominees!")
======================================== Lesson 6: For Loops, Part 1 ========================================
"""

"""
======================================== Lesson 7: For Loops, Part 2 ========================================
guests = [("Marcus", "lasagna"), ("Lena", "salad"), ("Sarah", "brownies")]

for guest in guests:
    name, dish = guest
    print(f"{name} is bringing {dish}")

# Challenge: Festival Lineup
# Each act in this festival lineup is a tuple: the band, their genre, and how many minutes they play.

lineup = [
    ("The Wailers", "reggae", 45),
    ("Daft Punk", "electronic", 90),
    ("Adele", "pop", 60),
    ("Metallica", "metal", 100),
]

# Loop over the lineup, unpacking each act into band, genre, and minutes. Use if/else to print a "long set" line for any act playing 90 minutes or more, and a normal line for the rest:
#   The Wailers (reggae) plays 45 minutes
#   Daft Punk (electronic) plays a long set: 90 minutes
#   Adele (pop) plays 60 minutes
#   Metallica (metal) plays a long set: 100 minutes

for act in lineup:
    band, genre, minutes = act
    if minutes >= 90:
        print(f"{band} ({genre}) plays a long set: {minutes} minutes")
    else:
        print(f"{band} ({genre}) plays {minutes} minutes")
======================================== Lesson 7: For Loops, Part 2 ========================================
"""
