class NegativeNumberError(Exception):
    """
    Custom exception raised when a negative number is encountered.
    """
    def __init__(self, message="A negative number is not allowed."):
        self.message = message
        super().__init__(self.message)

    def check_positive(number):
        """
        Checks if a number is positive.

        Args:
            number (int or float): The number to check.

        Raises:
            NegativeNumberError: If the number is negative.
        """
        if number < 0:
            raise NegativeNumberError(f"The number {number} is negative.")
        print(f"The number {number} is positive or zero.")

    # --- Example Usage ---
    try:
        check_positive(10)
        check_positive(-5)
    except NegativeNumberError as e:
        print(f"Caught an exception: {e}")