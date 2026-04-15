import pyjokes
import pyttsx3
import os

# MODULES 
# 1. External modules =  someone solved the problem prior and he want you to use it insteed of coading again.
# 2. Built in modules =  it dont require to install it externally ther are default given in our python program.
# to install any module write (pip install module name)

# Install an external module and use it to perform an operation of your interest


# print("joke is printing") for comment any line in python use (ctrl + /)
""" this is a
        multi line comment
in python programming"""
joke = pyjokes.get_joke()
print(joke)

# Print twinkle twinkle little star poem ?
print('''Twinkle, twinkle, little star,
How I wonder what you are!
Up above the world so high,
Like a diamond in the sky.

When the blazing sun is gone,
When he nothing shines upon,
Then you show your little light,
Twinkle, twinkle, all the night.

Then the traveler in the dark
Thanks you for your tiny spark,
How could he see where to go,
If you did not twinkle so?

In the dark blue sky you keep,
Often through my curtains peep
For you never shut your eye,
Till the sun is in the sky.

As your bright and tiny spark
Lights the traveler in the dark,
Though I know not what you are,
Twinkle, twinkle, little star.''')

# Use REPL and print the table of 5 using it.
print("5 * 1 = ", 5 * 1)
print("5 * 2 = ", 5 * 2)
print("5 * 3 = ", 5 * 3)
print("5 * 4 = ", 5 * 4)
print("5 * 5 = ", 5 * 5)
print("5 * 6 = ", 5 * 6)
print("5 * 7 = ", 5 * 7)
print("5 * 8 = ", 5 * 8)
print("5 * 9 = ", 5 * 9)
print("5 * 10 = ", 5 * 10)

# Write a python program to print the contents of a directory using the os module. Search online for the function which does that.

# Function to print contents of a directory
def print_directory_contents(directory):
    print(f"Contents of directory '{directory}':")
    try:
        # Use os.scandir() to iterate over directory entries
        with os.scandir(directory) as entries:
            for entry in entries:
                # Check if the entry is a file
                if entry.is_file():
                    print(f"File: {entry.name}")
                # Check if the entry is a directory
                elif entry.is_dir():
                    print(f"Directory: {entry.name}")
    except FileNotFoundError:
        # Handle case where directory is not found
        print(f"Directory '{directory}' not found.")


# Example usage:
directory_path = "."
print_directory_contents(directory_path)
engine = pyttsx3.init()
engine.say(directory_path)
engine.runAndWait()