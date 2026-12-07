"""
Update a Record in Binary File: 
Write a Python program to search for a student by Roll_No in student.dat and 
update their marks directly inside the binary file.
"""

import pickle

roll = int(input("Enter Roll No to update: "))
new_marks = float(input("Enter new marks: "))
found = False

with open("student.dat", "rb+") as f:
    try:
        while True:
            pos = f.tell()              # Save current position
            record = pickle.load(f)     # Read one record

            if record["Roll_No"] == roll:
                record["Marks"] = new_marks
                f.seek(pos)             # Go back to the start of this record
                pickle.dump(record, f)  # Overwrite with updated record
                found = True
                break
    except EOFError:
        pass

if found:
    print("Marks updated successfully.")
else:
    print("Roll No not found.")