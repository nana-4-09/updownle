import logic

Ok=False #checks whether the player won
guessno=1 #counts guesses

print("Guess the 5 letter word (lowercase)") 

while Ok==False : #unlimited guesses
    guess = input(f"Guess number {guessno}: ")
    if len(guess) != 5:
        print("ERROR: You have to guess a 5 letter word")
    else:
        guessno+=1
        letters = list(guess)
        hints = []

        if guess == logic.WinWord:
            print(f"You've guessed the word! It was {logic.WinWord}!")
            Ok=True #to stop loop
        else:
            for i in range(5):
                hints.append(logic.checkl(logic.WinLetters[i], letters[i]))
            print(" ".join(hints))