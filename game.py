import random #used for choosing the winning word randomly

def checkl(winl, guessl):
    if(winl>guessl):
        return "↑"
    elif(winl==guessl):
        return winl
    else:
        return "↓"

CandidateWords=["funky"] #list of possible winning words
WinWord=random.choice(CandidateWords) #choosing winning word
WinLetters=list(WinWord) 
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

        if guess == WinWord:
            print(f"You've guessed the word! It was {WinWord}!")
            Ok=True #to stop loop
        else:
            for i in range(5):
                hints.append(checkl(WinLetters[i], letters[i]))
            print(" ".join(hints))