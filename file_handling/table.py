#write the table from 1 to 20
def table():
    for i in range(1,21):
        tabl=""
        for j in range(1,11):
            tabl+=(f"{i}×{j}={i*j}\n")
        
            with open(f"table_{i}.txt","w") as a:
                a.write(tabl)
table()