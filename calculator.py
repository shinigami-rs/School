"""write an python program to 1. Menu-Driven Calculator using Functions:
Write a menu-driven Python program using user-defined functions to
perform addition, subtraction, multiplication, division, and modulus 
operations on two numbers."""

c=input("type 1 for additional\n2. subtraction\n3. multiplication\n4.division\n5. modulus")
v1=int(input("fist value"))
v2=int(input("second value"))
def add(a,b):
    print(a+b)
def sub(a,b):
    print(a-b)
def mult(a,b):
    print(a*b)
def divi(a,b):
    print(a/b)
def mod(a,b):
    print(a%b)
if c=="1":
    add(v1,v2)
elif c=="2":
    sub(v1,v2)
elif c=="3":
    mult(v1,v2)
elif c=="4":
    divi(v1,v2)
elif c=="5":
    mod(v1,v2)
else:
    print("sorry I can't help")