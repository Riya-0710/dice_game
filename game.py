import random
ch=input("wanna roll the dice?(y/n)").lower()
if ch=="y":
   print(random.randint(1,6))
elif ch=="n":
  print("thank you!") 
else:
   print("invalid input")