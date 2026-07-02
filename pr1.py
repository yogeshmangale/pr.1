print("Welcome to the interactive personal data collector!")

print()

name = (input('please enter your name:'))
age = int(input('please enter your age:'))
hight = float(input('please enter your hight in meters:'))
favourite_number = int(input('please enter your favourite numbers:'))

print()

print("Thank You! Here is the information we collected:")


print()

print(name)
print(type(name))
print(id(name))

print()

print(age)
print(type(age))
print(id(age))

print()

print(hight)
print(type(hight))
print(id(hight))

print()

print(favourite_number)
print(type(favourite_number))
print(id(favourite_number))

birth_year = 2026 - age

print (birth_year)

print("Thank you for using the Personal data collector . Goodbye!")
