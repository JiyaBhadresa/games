import random

from pip._internal.resolution.resolvelib import found_candidates

print("Welcome to Hangman Game")

words = ["apple", "banana", "mango", "strawberry", "jackfurit", "cherry", "guava"]
word = random.choice(words)

display = []
for letter in word:
    display.append("-")
lives = 6
while lives > 0:
    print("\nCurrent Word:")

    for letter in display:
        print(letter, end="")

    print("\n")

    for letter in display:
        print(letter, end=" ")

        guess = input("Guess a letter:")
        found = False
        for position in range(len(word)):
             if guess == word[position]:
                display[position] = guess
                found = True

        if found == False:
            lives -= 1
            print("Wrong guess")
            print("lives left =", lives)
        elif found == True:
            print("Correct")


        if "_" not in display:
            print("You win")
            print("the word was", word)
            break

        if lives == 0:
             print("you lose")
             print("the word u couldnt guess was:", word)