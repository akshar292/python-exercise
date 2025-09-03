# Given a string, return a new string where "not " has been added to the front. However, if the string already begins with "not", return the string unchanged.


s = input("Enter a string: ")

def not_string(s): 
    if s.startswith("not"):
        return s
    else:
        return "not " + s

print("Result:", not_string(s))

