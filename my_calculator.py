# This is a simple calculator program
num_1 =float(input("Enter the first number:"))
num_2 =float(input("Enter the second number:"))

# Choose an operation
operation = input("Choose an operation (+,-,*,/):")

# Perform the operation
if operation == "+":
    result = num_1 + num_2
    print("Result:",result)
elif operation == "-":
    result = num_1 - num_2
    print("Result:",result)
elif operation == "*":
    result = num_1 * num_2
    print("Result:",result)
elif operation == "/":
    if num_2 == 0:
        print("Error: cannot divide by zero")
    else:
        result = num_1 / num_2
        print("Result:",result)
else:
    print("Invalid operation. Please choose from +, -, *, or / .")
       


    

             