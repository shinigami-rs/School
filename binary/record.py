"""
11. Search a Record in Binary File: 
Write a Python program to search for a specific student by Roll_No in student.dat and 
display their details, or show "Record not found"."""

import pickle

roll = int(input("Enter Roll_No: "))
found = False

with open("student.dat", "rb") as f:
    try:
        while True:
            rec = pickle.load(f)
            if rec["Roll_No"] == roll:
                print(rec)
                found = True
                break
    except EOFError:
        pass

if not found:
    print("Record not found")
