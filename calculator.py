# Simple Calculator Program

print("Simple Calculator")
print("------------------")

# taking input from user
try:
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))
except:
    print("Invalid input. Please enter numbers only.")
    exit()

print("\nChoose operation:")
print("1. Addition (+)")
print("2. Subtraction (-)")
print("3. Multiplication (*)")
print("4. Division (/)")

choice = input("Enter your choice (1-4): ")

# performing operation
if choice == "1":
    result = num1 + num2
    print("Result:", result)

elif choice == "2":
    result = num1 - num2
    print("Result:", result)

elif choice == "3":
    result = num1 * num2
    print("Result:", result)

elif choice == "4":
    if num2 == 0:
        print("Cannot divide by zero.")
    else:
        result = num1 / num2
        print("Result:", result)

else:
    print("Invalid choice. Please select between 1 and 4.")
