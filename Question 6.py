def divide_numbers(numerator, denominator):
    """
    Divides two numbers and handles potential ZeroDivisionError and TypeError exceptions.

    Args:
        numerator: The number to be divided.
        denominator: The number to divide by.

    Returns:
        The result of the division if successful, otherwise None.
    """
    try:
        result = numerator / denominator
        return result
    except ZeroDivisionError:
        print("Error: Cannot divide by zero.")
        return None
    except TypeError:
        print("Error: Invalid input types. Both numerator and denominator must be numbers.")
        return None

# --- Example Usage ---

# Successful division
print(f"10 divided by 2 is: {divide_numbers(10, 2)}")

# Handling ZeroDivisionError
print(f"10 divided by 0 is: {divide_numbers(10, 0)}")

# Handling TypeError (string as denominator)
print(f"10 divided by 'a' is: {divide_numbers(10, 'a')}")

# Handling TypeError (list as numerator)
print(f"[1, 2] divided by 5 is: {divide_numbers([1, 2], 5)}")

# Demonstrate catching the custom exception
try:
    check_positive(10)      # This will not raise an exception
    check_positive(-5)      # This will raise a NegativeNumberError
    check_positive(0)       # This will not be reached due to the exception above
except NegativeNumberError as e:
    print(f"Caught an exception: {e}")

print("\nProgram continues after handling the exception.")