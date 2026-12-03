"""
2. String Character Counter: 
Write a Python program with a user-defined function that accepts a string 
and counts the number of uppercase letters, lowercase letters, digits, spaces, and 
special characters.
"""
def counts():
    upper=0
    low=0
    digi=0
    space=0
    spe=0
    st=input("enter;")
    for i in st:
        if i.isupper():
            upper+=1
        elif i.islower():
            low+=1
        elif i.isdigit():
            digi=+1
        elif i==" ":
            space+=1
        else:
            spe+=1
    print("uppercase letter ",upper,"\nlowercase letter ",low,"\ndigits ",digi,"\nspaces ",space, "\nspecial characters ",spe)
counts()
        
