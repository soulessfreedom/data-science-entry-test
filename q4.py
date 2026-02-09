def string_reverse(s):
    """
    Task 1
    - Create a function that reverses a given string (s).
    - s must be a string.
    - Return the reversed string.
    """
    if type(s) == str:
        x = ""
        i = len(s) - 1
        while i != -1:
            x = x + s[i]
            i -= 1
        return x


# Task 2
# Invoke the function "string_reverse" using the following scenarios:
# - "Hello World"
# - "Python"
#print(string_reverse("Hello World"))
string_reverse("Hello World")
#print(string_reverse("Python"))
string_reverse("Python")