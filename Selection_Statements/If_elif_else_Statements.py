# If-elif-else Statements
# Problem Statement:
# Write a Python program that stores a student's marks in a variable.
# If marks are 90 or above, print "Grade A".
# If marks are 75 or above, print "Grade B".
# If marks are 50 or above, print "Grade C".
# Otherwise, print "Grade D".

marks = int(input("Enter your marks:"))

if(marks >= 90):
    print("Grade A")
elif(marks >= 75):
    print("Grade B")
elif(marks >= 50):
    print("Grade C")
else:
    print("Grade D")