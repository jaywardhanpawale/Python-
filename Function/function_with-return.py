# Problem Statement:
# Define a function named square().
# The function should accept a number as a parameter.
# Calculate the square of the number.
# Return the result from the function.
# Take a number from the user and print the returned result.

no = int(input("Enter a number:"))
def square(no):
    result = no*no
    return result
answer = square(no)
print("The answer is:",answer)