#calculator 

def add(number1, number2):
    return number1 + number2
def subtract(number1, number2):
    return number1 - number2
def multiply(number1, number2):
    return number1 * number2
def divide(number1, number2):
    if number2 == 0:
        return "Error: Cannot divide by zero!"
    return number1 / number2
def power(number1, number2):
    return number1 ** number2
def percentage(number1, number2):
    if number2 == 0:
        return "Error: Cannot calculate percentage with a denominator of zero!"
    return (number1 / number2) * 100

number1 = float(input("Enter the first number: "))
number2 = float(input("Enter the second number: "))

print("\nPlease select an operation:")
print("1. Add")
print("2. Subtract")
print("3. Multiply")
print("4. Divide")
print("5. Percentage")
print("6. Exit")

choice = input("Enter your choice (1-6): ")

def calculator():
    if choice == '1':
        result = add(number1, number2)
        print(f"The result of {number1} + {number2} is: {result}")
    elif choice == '2':
        result = subtract(number1, number2)
        print(f"The result of {number1} - {number2} is: {result}")
    elif choice == '3':
        result = multiply(number1, number2)
        print(f"The result of {number1} * {number2} is: {result}")
    elif choice == '4':
        result = divide(number1, number2)
        print(f"The result of {number1} / {number2} is: {result}")
    elif choice == '5':
        result = percentage(number1, number2)
        print(f"The percentage of {number1} with respect to {number2} is: {result}")
    elif choice == '6':
        print("Thank you for using the calculator. Goodbye!")
    else:
        print("Invalid choice. Please select a valid operation.")
calculator()

print("End of the calculator program.")