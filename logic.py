import random #used for choosing the winning word randomly

def checkl(winl, guessl):
    if(winl>guessl):
        return "↑"
    elif(winl==guessl):
        return winl
    else:
        return "↓"

CandidateWords = [
    # a
    "apple", "adult", "angle", "alarm", "arrow",
    # b
    "brave", "bread", "beach", "brick", "board",
    # c
    "crane", "chair", "cloud", "climb", "candy",
    # d
    "dance", "dream", "drive", "daily", "diary",
    # e
    "eagle", "earth", "empty", "enjoy", "event",
    # f
    "funky", "flame", "fruit", "frost", "fancy",
    # g
    "ghost", "grape", "green", "giant", "glass",
    # h
    "heart", "happy", "horse", "house", "honey",
    # i
    "image", "input", "ideal", "index", "irony",
    # j
    "jolly", "juice", "jelly", "joker", "jewel",
    # k
    "knife", "knock", "kneel", "koala", "kebab",
    # l
    "light", "lemon", "laugh", "lunch", "label",
    # m
    "money", "music", "mouse", "magic", "maple",
    # n
    "night", "noise", "north", "nerve", "novel",
    # o
    "ocean", "olive", "onion", "orbit", "other",
    # p
    "plumb", "piano", "paper", "pearl", "plant",
    # q
    "queen", "quiet", "quick", "quote", "quilt",
    # r
    "river", "radio", "round", "robot", "rival",
    # s
    "stone", "smile", "sugar", "sheep", "storm",
    # t
    "tiger", "table", "toast", "train", "tulip",
    # u
    "uncle", "under", "union", "upper", "urban",
    # v
    "voice", "video", "vivid", "valve", "vapor",
    # w
    "water", "whale", "world", "waste", "wheat",
    # x
    "xerox", "xylem", "xenon", "xerus", "xylol",
    # y
    "young", "yield", "youth", "yacht", "yummy",
    # z
    "zebra", "zesty", "zonal", "zippy", "zones",
]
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