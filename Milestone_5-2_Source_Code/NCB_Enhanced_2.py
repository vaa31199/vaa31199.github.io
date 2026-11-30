import PySimpleGUI as psg
import os
import random
from pymongo.errors import PyMongoError
import DB_Helper

# Variable Initilization (For variables where placement doesn't matter)
fullNamesList = []
namesReturned = []
defaultList = ["Vince", "Will", "Alex", "Nathan", "Noah", "Phil", "Larry", "Mike O.", "Mike B.", "Trevor"]
programQuit = False
defaultLoaded = False
activeListName = ""

# First Window Layouts
welcome = [
    [psg.Text("Welcome to the Name Chooser Bot!")],
    [psg.Text("Please input the name of the list you'd like to draw a name from!")],
    [psg.InputText()],
    [psg.Button("Submit")]
]

welcomeDefaultList = [
    [psg.Text("Welcome to the Name Chooser Bot!")],
    [psg.Text("There was an issue loading the 'lists' directory.")],
    [psg.Text("The bot will draw from the hard-coded default list.")],
    [psg.Button("Okay")]
]

# Loads the first Window and finds List Directory
## If it doesn't exist, load the default list.
## If it does exist and it's empty, load the default list.
### window1 = psg.Window("Step 1", welcome)
try:
    availableLists = DB_Helper.getAvailableLists()
    if(len(availableLists) < 1):
        DB_Helper.seedDefaultList(defaultList)
except PyMongoError as e:
    print(f"Database connection failed ({e})' Loading hard-coded default list...")

# Loading and Functionality of First Window.
## Loading the directory was unsuccessful and the default list was loaded.
if defaultLoaded == True:
    window1 = psg.Window("Step 1", welcomeDefaultList)

    # Functionality
    while True:
        event, values = window1.read()
        if event == psg.WIN_CLOSED or event == "Okay":
            break
    window1.close()

## Loading the Directory worked as intended.        
else:
    window1 = psg.Window("Step 1", welcome)

    #Functionality
    while True:
        event, values = window1.read()
        if event == psg.WIN_CLOSED:
            break
        elif event == "Submit":
            chosenList = values[0].strip()
            if chosenList in availableLists:
                fullNamesList = DB_Helper.getAvailableNames(chosenList)
                activeListName = chosenList
                break
    window1.close()

# Main Program Loop
while programQuit != True:

    if len(fullNamesList) < 3:
        resetChoice = psg.popup_yes_no("There are not enough names to continue drawing. Reset the list?")
        if resetChoice == "Yes":
            DB_Helper.resetList(activeListName)
            fullNamesList = DB_Helper.getAvailableNames(activeListName)
            if len(fullNamesList) == 0:
                psg.popup_error(f"the list '{activeListName}' has no names in MongoDB.")
                break
        else:
            break

    # Second Window Layout
    number = [
        [psg.Text("The list has been loaded!")],
        [psg.Text("Please choose the number of names you want to have output!")],
        [
            psg.Button("1", disabled=len(fullNamesList) < 1),
            psg.Button("2", disabled=len(fullNamesList) < 2),
            psg.Button("3", disabled=len(fullNamesList) < 3)
        ]
    ]

    # Loading Second Window
    window2 = psg.Window("Step 2", number)
    numNames = 0

    # Second Window Functionality
    ## Do some experimenting with the 'elif' chain, see if you can find a better way to do it for the final polishes
    while True:
        event, values = window2.read()
        if event == psg.WIN_CLOSED:
            break
        elif event == "1":
            numNames = 1
            break
        elif event == "2":
            numNames = 2
            break
        elif event == "3":
            numNames = 3
            break
    window2.close()

    # Drawing of Names Functionality
    random.shuffle(fullNamesList)
    namesReturned = random.sample(fullNamesList, numNames) # From 6 lines to 1. No longer removes names from list, should probably look into that for final polishes.

    fullNamesList = [name for name in fullNamesList if name not in namesReturned]

    try:
        DB_Helper.markNamesAsDrawn(activeListName, namesReturned)
        DB_Helper.logDraw(activeListName, namesReturned)
    except PyMongoError as e:
        print(f"Could not save draw history: {e}")

    # Loading Third Window
    if numNames == 1: # oneName
        
        # Window Layout
        oneName = [
            [psg.Text("The bot has chosen {}!".format(namesReturned[0].strip()))],
            [psg.Button("Continue")]
        ]
        
        window3 = psg.Window("Output", oneName)

        # Third Window Functionality, One Name
        while True:
            event, values = window3.read()
            if event == psg.WIN_CLOSED or event == "Continue":
                break
    elif numNames == 2: # twoNames

        # Window Layout
        twoNames = [
            [psg.Text("Choose from these two names.")],
            [psg.Text("{0} or {1}?".format(namesReturned[0].strip(), namesReturned[1].strip()))],
            [psg.Button("Continue")]
        ]

        window3 = psg.Window("Output", twoNames)

        # Third Window Functionality, Two Names
        while True:
            event, values = window3.read()
            if event == psg.WIN_CLOSED or event == "Continue":
                break
    else: # threeNames

        # Window Layout
        threeNames = [
            [psg.Text("Choose from these three names.")],
            [psg.Text("{0}, {1}, and {2}.".format(namesReturned[0].strip(), namesReturned[1].strip(),namesReturned[2].strip()))],
            [psg.Button("Continue")]
        ]

        window3 = psg.Window("Output", threeNames)

        # Third Window Functionality, Three Names
        while True:
            event, values = window3.read()
            if event == psg.WIN_CLOSED or event == "Continue":
                break
    window3.close()

    # Fourth Window Layout
    end = [
        [psg.Text("Would you like to continue generating names?")],
        [psg.Button("Continue"), psg.Button("Exit")]
    ]

    # Loading Fourth Window
    window4 = psg.Window("End", end)

    # Fourth Window Functionality
    while True:
        event, values = window4.read()
        if event == psg.WIN_CLOSED or event == "Exit":
            programQuit = True
            break
        else:
            break
    window4.close()
