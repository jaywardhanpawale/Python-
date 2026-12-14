# id() Function

Name = "Jaywardhan"
Age = 21

print(id(Name))
print(id(Age))

a = 10
b = 10

print(id(a))    #Same memory Address
print(id(b))    #Same memory Adrress

#Python reuese immutable objects
#Both variables point to the same object

x = [1,2,3]
y = [1,2,3]

print(id(x))    #Different Address 
print(id(y))    #different Address

#List are mutable
#Separate memeory is allocated

