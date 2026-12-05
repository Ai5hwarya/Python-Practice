
# Python Basics - Day 2
# Topic: Input, Output and Type Conversion

# 1. Taking String Input
name = input("Enter your name: ")

# 2. Taking Integer Input
age = int(input("Enter your age: "))

# 3. Taking Float Input
cgpa = float(input("Enter your CGPA: "))

# 4. Displaying Output
print("\n----- Student Details -----")

print("Name:", name)
print("Age:", age)
print("CGPA:", cgpa)

# 5. Checking Data Types
print("\n----- Data Types -----")

print("Name:", type(name))
print("Age:", type(age))
print("CGPA:", type(cgpa))

# 6. Type Conversion
age_as_string = str(age)

print("\nAge converted to string:", age_as_string)
print("New data type:", type(age_as_string))
