def swap(x, y):
    """
    Task 1
    - Create a function that would swap the value of x and y using only x and y as variables.
    - x and y must be numeric.
    - Return -1 if x and y is not numeric, and
    - print the swapped values if both x and y are numeric.
    """
    # Get data type
    a = type(x)
    b = type(y)

    # Condition statement to check data type numeric and swap else return -1
    if isinstance(x, (int, float, complex)) and isinstance(y, (int, float, complex)):
      x = x+y
      y = x-y
      x = x-y
      txt = f"x = {x}  y = {y}"
      print(txt)
      return
    else:
      return -1


# Task 2
# Invoke the function "swap" using the following scenarios:
# - "Apple", 10
# - 9, 17

swap("Apple",10)
swap(9,17)
