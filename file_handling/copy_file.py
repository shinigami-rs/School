"""
8. Copy Filtered Lines to Another File: 
Write a Python program to read story.txt and copy all lines 
starting with the letter 'A' or 'a' into a new text file selected.txt.
"""
with open("story.txt","r") as r:
    x=r.readlines()
    for i in x:
        print(i)
        if i.startswith(("A","a")):
            with open ("selected.txt","w") as w:
                w.write(i)