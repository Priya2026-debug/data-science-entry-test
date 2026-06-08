def update_dictionary(dct, key, value):
    """
    Task 1
    - Create a function that updates a dictionary (dct) with a new key-value pair.
    - If the key already exists in dct, print the original value, then update its value.
    - Return the updated dictionary.
    """
    if key in dct:          # Check if the key already exists in the dictionary
        print(dct[key])
    dct[key] = value        # Update the dictionary with the new key-value pair
    return dct


# Task 2
# Invoke the function "update_dictionary" using the following scenarios:
# - {}, "name", "Alice"
# - {"age": 25}, "age", 26
update_dictionary({}, "name", "Alice")          # This will add the key "name" with the value "Alice" to the empty dictionary and return it.
update_dictionary({"age": 25}, "age", 26)      # This will print the original value of "age" (25), update it to 26, and return the updated dictionary.
