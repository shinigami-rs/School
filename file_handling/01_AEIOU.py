"""7. Count Vowels, Consonants, and Words: 
Write a Python program to read a text file notes.txt and 
count the total number of words, lines, vowels, and consonants."""

with open("note.txt","r") as r:
    c_wo=0
    c_vo=0
    c_co=0
    vo=["a","e","i","o","u","A","E","I","O","U"]
    #lo= ['B', 'C', 'D', 'F', 'G', 'H', 'J', 'K', 'L', 'M', 'N', 'P', 'Q', 'R', 'S', 'T', 'V', 'W', 'X', 'Y', 'Z']

    x=r.read()

    for i in x.split():
        c_wo+=1
        for j in i:
            if j in vo:
                c_vo+=1
            elif j.isalpha():
                c_co+=1
                
    
    print(c_wo,"Is The Total Number of Words")
    print(c_vo,"Is The Number of Vowels")
    print(c_co,"Is The Number of Consonants")
with open ("note.txt","r") as op:
    c_vo=0
    y=op.readlines()
    for k in y:
        c_vo+=1
    print(c_vo,"Is The Number of lines")