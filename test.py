x=int(input("Enter:"))
def prime(num):
    if num<2:
        return False
    for i in range(2,num):
        if num%i==0:
            return False
        print(num,"is an prime number")
        return True
prime(x)
