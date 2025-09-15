```python
while True:
    try:
        user_input = input("Please enter a number: ")
        number = float(user_input)
        print(f"You entered the valid number: {number}")
        break  # Exit the loop if the input is a valid number
    except ValueError:
        print("Invalid input! Please enter a valid number (e.g., 123, 45.67).")
```