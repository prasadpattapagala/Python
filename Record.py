# Input two numbers from the user
try:
    numerator = int(input("Enter the numerator: "))
    denominator = int(input("Enter the denominator: "))

    # Attempt division
    result = numerator / denominator
    print("Result:", result)




except ZeroDivisionError:
    print("Error: Division by zero is not allowed.")

except ValueError:
    print("Error: Please enter valid integers.")

finally:
    print("Program execution completed.")

