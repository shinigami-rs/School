"""
5. Dice Simulator (random Module):
 Write a Python program using the random module to 
 simulate rolling a six-sided dice 10 times and display the
   frequency of each outcome (1 to 6)."""
import random
c=0
for i in range(11):
  c+=1
  dice=random.randint(1,6)
  print("time: ",c, "output: ",dice)
