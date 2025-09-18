python
num1 = float(input("Enter first number: "))
    operator = input("Enter operator (+, -, , /, %, *): ")
    num2 = float(input("Enter second number: "))

    result = None
    
    if operator == '+':
        result = num1 + num2
    elif operator == '-':
        result = num1 - num2
    elif operator == '*':
        result = num1 * num2
    elif operator == '/':
        if num2 != 0:
            result = num1 / num2
        else:
            print("Error: Division by zero")
    elif operator == '%':
        if num2 != 0:
            result = num1 % num2
        else:
            print("Error: Modulo by zero")
    elif operator == '**':
        result = num1 ** num2
    else:
        print("Invalid operator.")
    
    if result is not None:
        print(f"Result: {result}")

except ValueError:
    print("Error: Please enter valid numbers")
except Exception as e:
    print(f"An unexpected error occurred: {e}")