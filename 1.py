print("Welcome to My Calculator")
print("1. Add")
print("2. Subtract")
print("3. Multiply")
print("4. Divide")

choice = int(input("Choose an operation (1-4): "))

a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

if choice == 1:
    result = a + b
    print("Answer =", result)

elif choice == 2:
    result = a - b
    print("Answer =", result)

elif choice == 3:
    result = a * b
    print("Answer =", result)

elif choice == 4:
    if b == 0:
        print("Cannot divide by zero!")
    else:
        result = a / b
        print("Answer =", result)

else:
    print("Invalid choice. Please run the program again.")