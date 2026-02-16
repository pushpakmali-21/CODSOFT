import random
import string

print("Password Generator")
print("------------------")

# asking user for password length
try:
    length = int(input("Enter desired password length: "))
except:
    print("Please enter a valid number.")
    exit()

if length <= 0:
    print("Length must be greater than 0.")
    exit()

# characters to use
characters = string.ascii_letters + string.digits + string.punctuation

# generating password
password = ""
for i in range(length):
    password += random.choice(characters)

# displaying password
print("\nGenerated Password:")
print(password)
