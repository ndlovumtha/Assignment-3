def classify_number():

    is_valid_input = False
    while not is_valid_input:
        try:
            num = int(input("Please enter an integer: "))
            is_valid_input = True
        except ValueError:
            print("That's not a valid integer. Please try again.")

    while num > 0:
        return "Positive"
    while num < 0:
        return "Negative"
    else:
        return "Zero"

# Example usage:
result = classify_number()
print(f"The number you entered is: {result}")