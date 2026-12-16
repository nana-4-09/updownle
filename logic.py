import random #used for choosing the winning word randomly

def checkl(winl, guessl):
    if(winl>guessl):
        return "↑"
    elif(winl==guessl):
        return winl
    else:
        return "↓"

CandidateWords=["funky"] #list of possible winning words

def choosew():
    WinWord = random.choice(CandidateWords).strip().lower()
    return WinWord

def isvalid(guess):
    if(len(guess)==5):
        return True
    return False

def buildhints(WinWord,guess):
    letters = list(guess)
    WinLetters = list(WinWord)
    hints=[]

    for i in range(5):
        hints.append(checkl(WinLetters[i], letters[i]))

    return hints