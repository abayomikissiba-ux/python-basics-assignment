# =========================================
# Task 1: Variables & Data Types
# =========================================

# Declaring variables
name = "Abayomi"
age = 30
height = 5.9
is_student = True
fruits = ["apple", "banana", "orange", "mango", "grape"]

# Printing variables and their data types
print(name, type(name))
print(age, type(age))
print(height, type(height))
print(is_student, type(is_student))
print(fruits, type(fruits))


# =========================================
# Task 2: User Input & Conditional Statements
# =========================================

user_age = int(input("Enter your age: "))

if user_age >= 18:
    print("You are eligible to vote.")
else:
    print("You are not eligible to vote.")


# =========================================
# Task 3: Loops
# =========================================

print("\nNumbers from 1 to 10:")

for number in range(1, 11):
    print(number)

print("\nEven numbers between 1 and 20:")

num = 2

while num <= 20:
    print(num)
    num += 2


# =========================================
# Task 4: Mini Challenge
# =========================================

fruit_list = ["apple", "banana", "orange", "mango", "grape"]

print("\nFruits in uppercase:")

for fruit in fruit_list:

    if fruit == "banana":
        continue

    print(fruit.upper())