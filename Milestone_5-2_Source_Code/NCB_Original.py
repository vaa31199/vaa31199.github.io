import PySimpleGUI as psg
import os
import random
from time import sleep
win1Layout = [
    [psg.Text("Welcome to Name Chooser Bot!")],
    [psg.Text("Please input the name of the list you'd like to draw a name from!")],
    [psg.InputText()],
    [psg.Button("Submit")]
]
win1 = psg.Window("Step 1", win1Layout)
os.chdir(r'C:\Users\asaro\Desktop\Programming\Python\Name_Chooser_Bot\Lists')
availableLists = os.listdir()
## Tests to see if the name given is in the Lists folder; if not, the program doesn't progress until a valid name is given.
while True:
    event, values = win1.read()
    if event == psg.WIN_CLOSED:
        break
    elif event == "Submit":
        ## Replace break with the OS mumbo jumbo; if name is in dir break the loop, if not do nothing.
        fileName = values[0] + '.txt'
        if fileName in availableLists:
            print("Console Test 1: Valid Name Given.")
            sourceDoc = "C:\\Users\\asaro\\Desktop\\Programming\\Python\\Name_Chooser_Bot\\Lists\\" + fileName
            break
    print('Name: ', values[0])
win1.close()
## Insert opening/reading functionality here.
names = []
openDoc = open(sourceDoc, 'r')
names = openDoc.readlines()
print("Console Test 2: List loaded.")
programQuit = False
# 
while programQuit != True:
    win2Layout = [
        [psg.Text("The list has been loaded!")],
        [psg.Text("Please choose the number of names you want to have output!")],
        [psg.Button("1"), psg.Button("2"), psg.Button("3")] ## Check for each individual event and manually pass in the number; possibly avoids confusion
    ]
    win2 = psg.Window("Step 2", win2Layout)
    numNames = 0
    while True:
        event, values = win2.read()
        if event == psg.WIN_CLOSED:
            break
        elif event == "1":
            print("Console Test 3: Number chosen.")
            numNames = 1
            break
        elif event == "2":
            print("Console Test 3: Number chosen.")
            numNames = 2
            break
        elif event == "3":
            print("Console Test 3: Number chosen.")
            numNames = 3
            break
    win2.close()
    ## Insert drawing of names functionality
    namesReturned = []
    random.shuffle(names)
    for i in range(numNames):
        n = random.randint(0,len(names) - 1)
        namesReturned.append(names[n])
        names.remove(names[n])
        i += 1
        sleep(0.5)
    print("Console Test 4: Names generated.")
    #
    if len(namesReturned) == 1:
        win3Layout1 = [
            [psg.Text("The bot has chosen {}!".format(namesReturned[0].strip()))],
            [psg.Text("Happy choosing!")],
            [psg.Button("Exit")]
        ]
        win3 = psg.Window("Output", win3Layout1)
        print("Console Test 5: Third window loaded.")
        while True:
            event, values = win3.read()
            if event == psg.WIN_CLOSED or event == "Exit":
                break
    elif len(namesReturned) == 2:
        win3Layout2 = [
            [psg.Text("Choose from these two names.")],
            [psg.Text("{0} or {1}?".format(namesReturned[0].strip(), namesReturned[1].strip()))],
            [psg.Button("Exit")]
        ]
        win3 = psg.Window("Output", win3Layout2)
        print("Console Test 5: Third window loaded.")
        while True:
            event, values = win3.read()
            if event == psg.WIN_CLOSED or event == "Exit":
                break
    else:
        win3Layout3 = [
            [psg.Text("Choose from these three names.")],
            [psg.Text("{0}, {1}, and {2}.".format(namesReturned[0].strip(), namesReturned[1].strip(),namesReturned[2].strip()))],
            [psg.Button("Exit")]
        ]
        win3 = psg.Window("Output", win3Layout3)
        print("Console Test 5: Third window loaded.")
        while True:
            event, values = win3.read()
            if event == psg.WIN_CLOSED or event == "Exit":
                break
    win3.close()
    win4Layout = [
        [psg.Text("Would you like to continue?")],
        [psg.Button("Continue"), psg.Button("Exit")],
    ]
    win4 = psg.Window("End", win4Layout)
    print("Console Test 6: Fourth Window Loaded.")
    while True:
        event, values = win4.read()
        if event == psg.WIN_CLOSED or event == "Exit":
            programQuit = True
            break
        else:
            break
    win4.close()
    print("Console Test 7: New Round Loading.")
    if len(names) < 3:
        print("Program has detected too few names! Please start the program again and reload the list to continue!")
        programQuit = True
