def check_divisibility(num, divisor):
    """
    Task 1
    - Create a function to check if the number (num) is divisible by another number (divisor).
    - Both num and divisor must be numeric.
    - Return True if num is divisible by divisor, False otherwise.
    """
    if not isinstance(num, (int, float)) or not isinstance(divisor, (int, float)):   # Check if both num and divisor are numeric
        raise ValueError("Both num and divisor must be numeric.")                    # Raise an error if either num or divisor is not numeric
    return num % divisor == 0                                                        # Return True if num is divisible by divisor, False otherwise


# Task 2
# Invoke the function "check_divisibility" using the following scenarios:
# - 10, 2
# - 7, 3
check_divisibility(10, 2)  # This will return True since 10 is divisible by 2
check_divisibility(7, 3)   # This will return False since 7 is not divisible by 3
