import logic

Ok=False #checks whether the player won
guessno=1 #counts guesses
WinWord = logic.choosew()

print("Guess the 5 letter word (lowercase)") 

while Ok==False : #unlimited guesses
    guess = input(f"Guess number {guessno}: ")
    if logic.isvalid(guess)==False:
        print("ERROR: You have to guess a 5 letter word")
    else:
        guessno+=1

        if guess == WinWord:
            print(f"You've guessed the word! It was {WinWord}!")
            Ok=True #to stop loop
        else:
            hints=logic.buildhints(WinWord,guess)
            print(" ".join(hints))