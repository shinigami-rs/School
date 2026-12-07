"""
10. Write and Read Student Records in Binary File: 
Write a Python program using the pickle module to store student records 
[Roll_No, Name, Marks] in student.dat and display all records."""

import pickle
with open("student.dat","wb") as w:
    c=0
    num=int(input("Enter the number of student"))

    x={}
    for i in range(num):
        c+=1
        name=input("Name:")
        roll=int(input("Roll_No.;"))
        mark=int(input("Mark;"))
        x[c]={"Roll_no":roll,"Name":name,"Mark":mark}
    pickle.dump(x,w)
with open ("student.dat","rb") as r:
    while True:
        try:
             x=pickle.load(r)
             print(x)
        except:
            break