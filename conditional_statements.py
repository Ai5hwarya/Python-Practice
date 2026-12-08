
# Python Practice - Day 4
# Topic: Conditional Statements

# --------------------------------
# 1. IF STATEMENT
# --------------------------------

age = 20

if age >= 18:
    print("Eligible to vote")


# --------------------------------
# 2. IF-ELSE STATEMENT
# --------------------------------

number = 10

if number % 2 == 0:
    print("Even Number")
else:
    print("Odd Number")


# --------------------------------
# 3. IF-ELIF-ELSE STATEMENT
# --------------------------------

marks = 85

if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 50:
    print("Grade C")
else:
    print("Fail")


# --------------------------------
# 4. NESTED IF STATEMENT
# --------------------------------

age = 22
has_id = True

if age >= 18:
    if has_id:
        print("Access Granted")
    else:
        print("ID Required")
else:
    print("Access Denied")


# --------------------------------
# 5. CLOUDY AI APPLICATION
# Basic Login Risk Detection
# --------------------------------

failed_attempts = 6
risk_score = 85

if failed_attempts >= 5 and risk_score >= 70:
    print("High Risk Activity Detected!")

elif failed_attempts >= 3:
    print("Suspicious Login Activity!")

else:
    print("Normal Login Activity")
