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