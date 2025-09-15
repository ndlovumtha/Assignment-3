def calculate_average(*args):
    
    if not args:
        return 0.0

    total = sum(args)
    count = len(args)
    return total / count

# Example Usage:
# Calculate the average of three numbers
average1 = calculate_average(10, 20, 30)
print(f"The average of 10, 20, and 30 is: {average1}")

# Calculate the average of five numbers
average2 = calculate_average(5.5, 6.5, 7.5, 8.5, 9.5)
print(f"The average of 5.5, 6.5, 7.5, 8.5, and 9.5 is: {average2}")

# Calling the function with no arguments
average3 = calculate_average()
print(f"The average with no arguments is: {average3}")