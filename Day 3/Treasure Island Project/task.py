print(r'''
*******************************************************************************
          |                   |                  |                     |
 _________|________________.=""_;=.______________|_____________________|_______
|                   |  ,-"_,=""     `"=.|                  |
|___________________|__"=._o`"-._        `"=.______________|___________________
          |                `"=._o`"=._      _`"=._                     |
 _________|_____________________:=._o "=._."_.-="'"=.__________________|_______
|                   |    __.--" , ; `"=._o." ,-"""-._ ".   |
|___________________|_._"  ,. .` ` `` ,  `"-._"-._   ". '__|___________________
          |           |o`"=._` , "` `; .". ,  "-._"-._; ;              |
 _________|___________| ;`-.o`"=._; ." ` '`."\ ` . "-._ /_______________|_______
|                   | |o ;    `"-.o`"=._``  '` " ,__.--o;   |
|___________________|_| ;     (#) `-.o `"=.`_.--"_o.-; ;___|___________________
____/______/______/___|o;._    "      `".o|o_.--"    ;o;____/______/______/____
/______/______/______/_"=._o--._        ; | ;        ; ;/______/______/______/_
____/______/______/______/__"=._o--._   ;o|o;     _._;o;____/______/______/____
/______/______/______/______/____"=._o._; | ;_.--"o.--"_/______/______/______/_
____/______/______/______/______/_____"=.o|o_.--""___/______/______/______/____
/______/______/______/______/______/______/______/______/______/______/_____ /
*******************************************************************************
''')
print("Welcome to Treasure Island.")
print("Your mission is to find the treasure.")

scelta = input("Sei davanti ad un bivio devi scegliere se andare a destra o a sinistra").lower()
if scelta == "sinistra":
    print("Game Over")
else:
    print("Perfetto hai scelto il bivio Giusto.")
    scelta = input("Ora ti trovi vicino ad un fiume, devi decidere se attraversarlo "
                   "a nuoto o aspettare una barca").lower()
    if scelta == "nuoto":
        print("Game Over")
    else:
        print("Perfetto hai fatto la scelta giusta.")
        scelta = input("Ora devi scgliere quale porta aprire la gialla, "
                       "la rossa o la verde").lower()
        if scelta == "gialla":
            print("You Win")
        elif scelta == "verde":
            print("Game Over")
        elif scelta == "rossa":
            print("Game Over! Stai andando a fuoco")
        else:
            print("Game Over")
