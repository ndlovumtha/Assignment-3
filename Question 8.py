import random

def generate_random_numbers(count, min_val, max_val):
    """
    Generates a list of random integers.

    Args:
        count (int): The number of integers to generate.
        min_val (int): The minimum value (inclusive).
        max_val (int): The maximum value (inclusive).

    Returns:
        list: A list of random integers.
    """
    return [random.randint(min_val, max_val) for _ in range(count)]

def calculate_average(numbers):
    """
    Calculates the average of a list of numbers.

    Args:
        numbers (list): A list of numbers.

    Returns:
        float: The average of the numbers. Returns 0 if the list is empty.
    """
    if not numbers:
        return 0.0
    return sum(numbers) / len(numbers)

# Main part of the program
# Generate a list of 10 random integers between 1 and 100
random_integers = generate_random_numbers(10, 1, 100)

# Calculate the average of the generated numbers
avg = calculate_average(random_integers)

# Print the results
print("Generated list of numbers:", random_integers)
print(f"The average of the numbers is: {avg:.2f}")
