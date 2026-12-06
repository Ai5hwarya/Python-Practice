
# Python Basics - Day 3
# Topic: Python Operators

# --------------------------------
# 1. ARITHMETIC OPERATORS
# --------------------------------

a = 20
b = 10

print("----- Arithmetic Operators -----")

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Floor Division:", a // b)
print("Modulus:", a % b)
print("Exponentiation:", a ** b)


# --------------------------------
# 2. COMPARISON OPERATORS
# --------------------------------

print("\n----- Comparison Operators -----")

x = 15
y = 10

print("Equal:", x == y)
print("Not Equal:", x != y)
print("Greater Than:", x > y)
print("Less Than:", x < y)
print("Greater Than or Equal:", x >= y)
print("Less Than or Equal:", x <= y)


# --------------------------------
# 3. LOGICAL OPERATORS
# --------------------------------

print("\n----- Logical Operators -----")

is_student = True
has_id = True

print("AND:", is_student and has_id)
print("OR:", is_student or has_id)
print("NOT:", not is_student)


# --------------------------------
# 4. ASSIGNMENT OPERATORS
# --------------------------------

print("\n----- Assignment Operators -----")

score = 10

score += 5
print("After +=:", score)

score -= 2
print("After -=:", score)

score *= 2
print("After *=:", score)

score /= 2
print("After /=:", score)


# --------------------------------
# 5. MEMBERSHIP OPERATORS
# --------------------------------

print("\n----- Membership Operators -----")

languages = ["Python", "Java", "C++"]

print("Python exists:", "Python" in languages)
print("JavaScript missing:", "JavaScript" not in languages)


# --------------------------------
# 6. IDENTITY OPERATORS
# --------------------------------

print("\n----- Identity Operators -----")

value1 = None
value2 = None

print("Same object:", value1 is value2)
print("Different object:", value1 is not value2)


# --------------------------------
# 7. PRACTICAL APPLICATION
# Cloudy AI - Basic Risk Analysis
# --------------------------------

print("\n----- Cloudy AI Risk Analysis -----")

failed_attempts = 6
risk_score = 85
is_new_location = True

if failed_attempts >= 5 and risk_score >= 70:
    print("High Risk Activity Detected!")

elif is_new_location or failed_attempts >= 3:
    print("Suspicious Activity Detected!")

else:
    print("Normal Login Activity")
