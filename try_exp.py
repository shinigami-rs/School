"""
6. Exception Handling (try-except-finally):
Write a Python program to demonstrate exception handling by catching 
ZeroDivisionError, ValueError, and IndexError during user input and list indexing.
"""
x=[20,8,0]
try:
    s=input("enter the number 1 to 20")
    inde=int(s)
    divi=x[inde]
    out=100/divi
except ValueError :
    print("value in invalid")
except IndexError:
    print("index is not found")
except ZeroDivisionError:
    print("maths not found division of 0 zero")

    