def swap(x,y):
    if type(x) == int and type(y) == int:#check if both x and y are numeric
        x = x + y
        y = x - y
        x = x - y
        print(x,y)  
    else:
        return -1#not numeric, return -1

# Task 2
# Invoke the function "swap" using the following scenarios:
# - "Apple", 10
# - 9, 17
swap("Apple",10)
swap(9,17)