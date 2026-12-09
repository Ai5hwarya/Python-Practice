
# Day 5: Python Loops
# Learning for loops and while loops

# 1. FOR LOOP
print("FOR LOOP")

for number in range(1, 6):
    print(number)


# 2. ITERATING THROUGH A LIST
print("\nITERATING THROUGH A LIST")

languages = ["Python", "Java", "C++"]

for language in languages:
    print(language)


# 3. WHILE LOOP
print("\nWHILE LOOP")

count = 1

while count <= 5:
    print(count)
    count += 1


# 4. BREAK STATEMENT
print("\nBREAK STATEMENT")

for number in range(1, 6):
    if number == 4:
        break
    print(number)


# 5. CONTINUE STATEMENT
print("\nCONTINUE STATEMENT")

for number in range(1, 6):
    if number == 3:
        continue
    print(number)


# 6. CLOUDY AI - LOGIN MONITORING
print("\nCLOUDY AI LOGIN MONITORING")

login_attempts = [
    "Normal",
    "Suspicious",
    "Normal",
    "Suspicious"
]

for attempt in login_attempts:
    if attempt == "Suspicious":
        print("Alert: Suspicious login detected!")
    else:
        print("Normal login activity.")
