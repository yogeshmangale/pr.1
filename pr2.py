print('Welcome to the Pattern Generator and Number Analyzer!')

print()
print()
print('select an option:')
print('1.right-aangled Triangle')
print('2.Pyramid')
print('3.left-angle triangle')
print('4.Analyze a Range of Numbers')

print()

print(input("enter your chpice: "))
print()

a = int(input("enter the number of rows for the pattern: "))

print()

print('pattern:')

print()

for i in range(a):
    for j in range(1, i+2):
        print(a, end = " ")
        a = a+1
    print()
    

print("---------------------------------------------------------------")

print()
print()

print("select an option:")
print("1. Right-angled Tringle")
print("2. Pyramid ")
print("3. Left-angle Tringle")
print("4. Analyze a range of numbers")
print()
print ("Enter your choie: ")
print()

start = int(input("Enter the start of the range: "))
end = int(input("Enter the end of the range: "))
s = 0

print()

for i in range(start, end + 1):
    if i % 2 == 0:
        s = s + i
        print(i, end=" ")

print()
print(f"sum is: {s} even")

print('-------------------------------------------')

print()
for i in range(start, end + 1):
    if i % 3 == 0:
        print(i, end=" ")
print()
print(f"sum is: {s} odd")




