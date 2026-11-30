import PySimpleGUI as psg
import os
import random
from time import sleep # Maybe don't use this one? We'll see.

# Variable Initilization (For variables where placement doesn't matter)
fullNamesList = []
namesReturned = []
defaultList = ["Vince", "Will", "Alex", "Nathan", "Noah", "Phil", "Larry", "Mike O.", "Mike B.", "Trevor"]
programQuit = False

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
defaultLoaded = False
try:
    os.chdir('.\\lists')
    availableLists = os.listdir()
    if(len(availableLists) < 1):
        raise ValueError("Directory is empty.")
except FileNotFoundError:
    print("lists directory not found; Loading default list...")
    fullNamesList = defaultList
    defaultLoaded = True
except ValueError:
    print("lists directory is present, but empty. Loading default list...")
    fullNamesList = defaultList
    defaultLoaded = True
else:
    print("lists directory is present and has at least one list to use.")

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
            fileName = values[0] + '.txt'
            if fileName in availableLists:
                sourceDoc = fileName
                # print("Works")
                break
    window1.close()

# Reading the input list and storing the contents to the program
openDoc = open(sourceDoc, 'r')
fullNamesList = openDoc.readlines()

# Main Program Loop
while programQuit != True:

    # Second Window Layout
    number = [
        [psg.Text("The list has been loaded!")],
        [psg.Text("Please choose the number of names you want to have output!")],
        [psg.Button("1"), psg.Button("2"), psg.Button("3")]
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
    ## FIXME: First Enhancement- See if we can do this in fewer lines. 
    random.shuffle(fullNamesList)
    namesReturned = random.sample(fullNamesList, numNames) # From 6 lines to 1. No longer removes names from list, should probably look into that for final polishes.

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

    # Extra continue functionality
    ## Making sure there are enough names on the list to continue.
    ### Should probably say this in a window  - final polishes?
    ## Largely unnecessary after First Enhancement.
    if len(fullNamesList) < 3:
        print("Program has detected too few names! Please restart the program and reload the list to continue!")
        programQuit = True

    # FIXME: Second Enhancement- MongoDB Functionality
    ## Doesn't have to be at this part of the file, just serves as a reminder that this is the plan.
