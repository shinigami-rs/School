"""
4. Student Marks Dictionary: 
Write a Python program to store roll 
numbers, names, and marks of N students in a dictionary, and display 
the details of students scoring above 75%."""

num=int(input("enter no. of students:"))
data={}
for i in range(num):
    roll=int(input("enter the roll no.:"))
    name=input("Name:")
    marks=float(input("Marks (%):"))
    data[roll]={"name":name,"marks":marks}
for i in data.values():
    if i["marks"]>=75.0:
        print(i)