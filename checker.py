import re

print("-" * 40)
print("Password Strength Checker")
print("-" * 40)

password = input("Enter password: ")

score = 0

# Length check
if len(password) >= 8:
    score += 1

# Uppercase
if re.search(r"[A-Z]", password):
    score += 1

# Lowercase
if re.search(r"[a-z]", password):
    score += 1

# Number
if re.search(r"[0-9]", password):
    score += 1

# Special character
if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
    score += 1

print("\nResults:")

if score <= 2:
    print("Weak Password ❌")
elif score == 3:
    print("Moderate Password ⚠️")
else:
    print("Strong Password ✅")

print(f"Score: {score}/5")
