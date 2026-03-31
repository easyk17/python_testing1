while True:
    operation = input("Enter operations to be done: ( Add(+), Sub(-), Multiply(*), Division(/) or type 'q' to quit: ")
    
    if operation == "q":
     break
    
    num1 = float(input("Enter the First Number: "))
    num2 = float(input("Enter the Second Number: "))

    if operation == "+":
        result = num1 + num2
    elif operation == "-":
        result = num1 - num2
    elif operation == "*":
        result = num1 * num2
    elif operation == "/":
        if num2 ==0:
            result = "Error: Zero se divide nahi kar sakte "
        else:
            result = num1 / num2
    
    print("Result: ", result)

