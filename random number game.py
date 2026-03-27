import random
number=random.randint(0,100)
print("Welcome To The Guessing Game")
print("----------------------------")
guess=int(input("Guess a number! "))
while guess != number:
    if guess <= number:
        print("The number is bigger than your guess")
    elif guess >= number:
        print("The number is smaller than your guess")    
    guess = int(input("Guess another number "))
print("congratulations you got the number!")        
    
     


