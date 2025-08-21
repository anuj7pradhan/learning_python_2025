'''
Pass by reference
Pass by value
    -> immutable on=bjects - strings, integers, float, tuple)
    -> When passed to function, a copy of the object is created and assigned to local variable inn the function
    -> Any change made to them inside function do not affect the original variable outside function
'''
def addOne(x):
    x = x + 1
    print("Inside function:",x)
x = 5
addOne(x)
print("Outside funnction:",x)

print("========================")