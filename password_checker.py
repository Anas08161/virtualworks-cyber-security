password = input("Enter password: ")
score = 0

if len(password) >= 8:
    score = score + 1
    print("Length OK")
else:
    print("Too short, need 8+")

if any(c.isupper() for c in password):
    score = score + 1
    print("Uppercase OK")
else:
    print("Add 1 uppercase")

if any(c.islower() for c in password):
    score = score + 1
    print("Lowercase OK")
else:
    print("Add 1 lowercase")

if any(c.isdigit() for c in password):
    score = score + 1
    print("Number OK")
else:
    print("Add 1 number")

if any(c in "!@#$%^&*_-" for c in password):
    score = score + 1
    print("Symbol OK")
else:
    print("Add 1 symbol like @")

print("Score:", score, "/5")
if score <= 2:
    print("Strength: Weak")
elif score <= 4:
    print("Strength: Medium")
else:
    print("Strength: Strong")
