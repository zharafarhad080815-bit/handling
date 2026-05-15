try:
    a,b= eval(input("Enter two numbers separated by a comma: "))
    result = a / b
    print("The result of the division is:", result)
except ZeroDivisionError:
    print("Error: Division by zero is not allowed.")
except SyntaxError:
    print("Error: Please enter the numbers in the correct format (separated by a comma).")
except Exception as e:
    print("An unexpected error occurred:", e)  
else:
    print("Division performed successfully.")
finally:
    print("This block will always execute, regardless of exceptions.")