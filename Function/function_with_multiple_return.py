# Problem Statement:
# Define a function named calculate().
# The function should accept two numbers.
# Calculate their sum and difference.
# Return both results from the function.
# Take two numbers from the user and print the returned results.

No1 = int(input("Enter a number1:"))
No2 = int(input("Enter a number2:"))

def calculate(No1,No2):
    sum = No1 + No2
    sub = No1 - No2
    return sum,sub
sum,sub = calculate(No1,No2)

print("Addition is:",sum)
print("Subtraction is:",sub)