
# Day 6: Python Functions

# 1. Simple Function
def greet():
    print("Hello, Welcome to Python!")

greet()


# 2. Function with Parameters
def greet_user(name):
    print("Hello", name)

greet_user("Student")


# 3. Function with Two Parameters
def add(a, b):
    print("Addition:", a + b)

add(10, 20)


# 4. Function with Return
def multiply(a, b):
    return a * b

result = multiply(5, 4)
print("Multiplication:", result)


# 5. Function with Default Parameter
def welcome(name="Student"):
    print("Welcome", name)

welcome()
welcome("Python Learner")


# 6. Function to Check Even or Odd
def check_number(number):
    if number % 2 == 0:
        return "Even"
    else:
        return "Odd"

print(check_number(8))
print(check_number(7))


# 7. Function to Find Square
def square(number):
    return number * number

print("Square:", square(5))
