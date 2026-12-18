# Problem Statement:
# Define a function named greet().
# The function should accept a name as a parameter.
# Give the name parameter a default value of "Guest".
# Print "Hello" followed by the name.
# Call the function once without giving a name.
# Call the function again by giving your name.

name = input("Enter the name:")
def greet(name ="Guest"):
    print("Hello",name)

greet()
greet(name)