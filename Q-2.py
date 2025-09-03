
# Given 2 ints, a and b, return True if one if them is 10 or if their sum is 10.

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

def makes10(a, b):
    if a == 10 or b == 10:
        return True
    elif a + b == 10:
        return True
    else:
        return False


print("Result:", makes10(a, b))
