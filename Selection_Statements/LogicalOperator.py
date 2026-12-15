# Logical Operator 
# Problem Statement:
# Write a Python program that stores a person's age and student status.
# If the person is below 25 AND is a student,
# print "Student discount is available."
# Otherwise, print "Student discount is not available."

Age = int(input("Enter your age:"))
person = input("Enter if a person is student or not:")

if (Age <=25 and person == "Student"):
    print("Student discount is available.")
else:
    print("Student discount is not available.")