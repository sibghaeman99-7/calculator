print("Simple Calculator")

# user se input lena
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

# operation choose karna
op = input("Enter operation (+, -, *, /): ")

# calculation
if op == '+':
    print("Result:", num1 + num2)

elif op == '-':
    print("Result:", num1 - num2)

elif op == '*':
    print("Result:", num1 * num2)

elif op == '/':
    if num2 != 0:
        print("Result:", num1 / num2)
    else:
        print("Cannot divide by zero")

else:
    print("Invalid operation")