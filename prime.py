"""
3. Prime & Palindrome List Filter: 
Write a Python program using separate user-defined 
functions to check whether a number is prime and display all 
palindrome numbers from a given list of integers.
"""

def prime(n):
    if n < 2:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True

def palindrome(n):
    s = str(n)
    return s == s[::-1]

# Given list of integers
numbers = [11, 15, 22, 29, 44, 101, 121, 131]

print("Prime numbers:")
for num in numbers:
    if prime(num):
        print(num, end=" ")

print("\nPalindrome numbers:")
for num in numbers:
    if palindrome(num):
        print(num, end=" ")
