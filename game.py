import random #used for choosing the winning word randomly

CandidateWords=["funky"] #list of possible winning words
WinWord=random.choice(CandidateWords) #choosing winning word
Ok=False #checks whether the player won
guessno=1 #counts guesses

print("Guess the 5 letter word (lowercase)") 

while Ok==False : #unlimited guesses
    guess = input(f"Guess number {guessno}: ")
    guessno+=1
    letters = list(guess)

    if(guess in WinWord):
        print(f"You've guessed the word! It was {WinWord}!")
        Ok=True #to stop loop
    else:
        print(letters) #if player didn't win, print the list of letters