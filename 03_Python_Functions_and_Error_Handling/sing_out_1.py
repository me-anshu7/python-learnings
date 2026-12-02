"""
======================================== Lesson 5: Project: Get Up and Running ========================================
======================================== Lesson 5: Project: Get Up and Running ========================================
"""
# Challenge: Get the App Running

# The app has show_queue stubbed and the "quit" command wired up.
# Two more functions need stubs, and the loop only handles "quit" so far.

# 1. Stub add_singer and remove_singer, following the show_queue example: each takes queue, has a one-sentence docstring, and prints a placeholder like "[add a singer]".

# 2. Finish the if/elif/else chain. When the command is "add" or "remove", call the matching function.

# 3. Add an else that handles when the app receives an unrecognized command (see the example below).

# 4. Call run_app(queue) and test it. Make sure add, remove, and quit each work, and that typing a command that doesn't exist, like "sing", prints your message and doesn't crash the app.

"""
Example Output:

============================================
Welcome to Sing Out: A Karaoke Queue Manager
============================================

[the queue goes here]

Options: add / remove / quit
> add

[add a singer]

> sing

Sorry, I don't know the command 'sing'.

> quit

The queue is closed. Good night!
"""

queue = [("Annie", "Dancing Queen"), ("Allen", "Country Roads")]

# - show a list of commands (Done)
# - show the queue
# - respond to commands:
#   - add a singer
#   - remove a singer
#   - quit or exit the program (keep running until the user quits) (Done)


def show_queue(queue):
    """Print everyone currently in the queue"""
    print("[the queue goes here]")


def add_singer(queue):
    """Ask for a singer and add them to the queue"""
    print("[add a singer]")


def remove_singer(queue):
    """Remove singer from the queue"""
    print("[remove a singer]")


def run_app(queue):
    print("=" * 44)
    print("Welcome to Sing Out: A Karaoke Queue Manager")
    print("=" * 44)

    is_running = True

    while is_running:
        show_queue(queue)
        print()
        print("Options: add / remove / quit")
        command = input("> ")

        if command == "quit":
            is_running = False
            print("The queue is closed. Good night!")
        elif command == "add":
            add_singer(queue)
        elif command == "remove":
            remove_singer(queue)
        else:
            print(f"Sorry, I don't know the command '{command}'.")


run_app(queue)
