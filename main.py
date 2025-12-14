import random
print("Enter the range of number you want me to guess")
lower=int(input("Enter the lower bound"))
upper=int(input("Enter the upper bound"))
computer_guess=random.randint(lower,upper)

chances=5
while chances>0:
    user=int(input("enter the number")) 
    chances=chances-1   
    print()
    if user<computer_guess:
       print("Guess a higher number")
    elif user>computer_guess:
       print("Guess a lower number")
    elif user==computer_guess:
       print("Yes,That the correct number which i picked")
       break
    elif chances==0:
       print("Chances are over,You lost")