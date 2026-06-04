import random
number = random.randint(1,100)
print("Welcome to Number guessing game")

while True:
    guess = int(input("Enter your guessed number:"))

    if guess < number:
        print("higher")
    elif guess > number:
        print("lower")
    else:
        print("yayy! you guessed it")
        print(number)


