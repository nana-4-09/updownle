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
    winword = random.choice(CandidateWords)
    winletters = list(winword)
    return winword, winletters

def isvalid(guess):
    if(len(guess)==5):
        return True
    return False