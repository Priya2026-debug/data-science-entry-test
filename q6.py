def find_first_negative(lst):
    """
    Task 1
    - Create a function that finds the first negative number in a list (lst).
    - Return the first negative number if found, otherwise return "No negatives".
    - Use a while loop to implement this.
    """
    index = 0                   # Initialize index to 0 to start checking from the first element of the list
    while index < len(lst):     # Loop through the list until the end is reached
        if lst[index] < 0:      # Check if the current element is negative
            return lst[index]   # Return the first negative number found
        index += 1              # Move to the next element in the list
    return "No negatives"       # Return "No negatives" if no negative number is found in the list


# Task 2
# Invoke the function "find_first_negative" using the following scenario:
# - [3, 5, -1, 7, -2, 8]
# - [2, 10, 7, 0]
find_first_negative([3, 5, -1, 7, -2, 8])  # This will return -1, the first negative number in the list
find_first_negative([2, 10, 7, 0])        # This will return "No negatives" since there are no negative numbers in the list