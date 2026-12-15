# Nested If Statement
# Problem Statement:
# Write a Python program that stores a person's age and citizenship status.
# First, check if the person is 18 or above.
# If they are 18 or above, check if they are a citizen.
# If both conditions are true, print "Eligible to vote."
# Otherwise, print the appropriate message.

age = int(input("Enter your age:"))
status = input("Enter your citizenship status:")
if age >= 18:
   if status == "citizen":
      print("Eligible to vote")
   else:
      print("Not Eligible to vote.")
else:
   print("Not eligible to vote.")