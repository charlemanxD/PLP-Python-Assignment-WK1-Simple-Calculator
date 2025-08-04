# Basic Calculator Program

# Get the first number from the user and convert it to a floating-point number.
num1 = float(input("Enter the first number: "))
    
# Get the second number.
num2 = float(input("Enter the second number: "))
    
# Get the desired mathematical operation from the user.
operator = input("Enter an operation (+, -, *, /): ")

# Check the operator and perform the corresponding calculation.
if operator == '+':
    result = num1 + num2
    print(f"{num1} + {num2} = {result}")
    
elif operator == '-':
    result = num1 - num2
    print(f"{num1} - {num2} = {result}")
    
elif operator == '*':
    result = num1 * num2
    print(f"{num1} * {num2} = {result}")

elif operator == '/':
    result = num1 / num2
    print(f"{num1} / {num2} = {result}")
