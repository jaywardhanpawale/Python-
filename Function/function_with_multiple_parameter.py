# Problem Statement:
# Define a function named add() that accepts two numbers.
# The function should add the two numbers and print the result.
# Take two numbers from the user and call the function.

No1 = int(input("Enter Number 1:"))
No2 = int(input("Enter number 2:"))

def add(No1,No2):
    result = No1 + No2
    print("The Addition is:",result)
add(No1,No2)