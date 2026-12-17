student ={
    "Name":"Amit",
    "Age":22,
    "Marks": 89
}

#Access
print(student["Name"])

#Update
student["Age"] = 25
print(student)

#Add
student["City"] = "Pune"
print(student)

#Delete
del student["Marks"]
print(student)
