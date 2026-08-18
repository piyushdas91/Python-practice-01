secretWord = "secret"
guess = ""
guesses = 0
outOfGuesses = False
while guess != secretWord and not outOfGuesses:
    if guesses < 3:
        guess = input("Guess the secret word: ")
        guesses += 1
    else:
        outOfGuesses = True

if outOfGuesses:
    print("You Lose!")
else:
    print("You Win!")