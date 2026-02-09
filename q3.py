def update_dictionary(dct, key, value):
    """
    Task 1
    - Create a function that updates a dictionary (dct) with a new key-value pair.
    - If the key already exists in dct, print the original value, then update its value.
    - Return the updated dictionary.
    """
    if dct.get(key) is not None:
        print(dct[key])
    dct[key] = value#add or update the key either way
    return dct


# Task 2
# Invoke the function "update_dictionary" using the following scenarios:
# - {}, "name", "Alice"
# - {"age": 25}, "age", 26
dic = {}
update_dictionary(dic, "name", "Alice")
#print(dic)
dic = {"age": 25}
update_dictionary(dic, "age", 26)
#print(dic)