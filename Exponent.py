def power_calculator(base, exponent):
    result = 1
    # Multiply result by base, exponent number of times
    for _ in range(exponent):
        result *= base
    return result

# Get input from the user
try:
    base_number = float(input("Enter the base number: "))
    exponent_number = int(input("Enter the exponent (n number): "))
    
    if exponent_number < 0:
        print("Exponent must be a non-negative integer.")
    else:
        # Calculate and display the result
        answer = power_calculator(base_number, exponent_number)
        print(f"The result of {{base_number}} to the power of {{exponent_number}} is: {{answer}}")

except ValueError:
    print("Invalid input. Please enter valid numbers.")